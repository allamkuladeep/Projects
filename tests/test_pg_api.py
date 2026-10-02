"""HTTP-level tests: a real ThreadingHTTPServer on port 0 with app.Handler; catalog/progress/work dirs patched."""
import http.client
import json
import shutil
import socket
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock

import app
import playground.api as api
import playground.catalog as catalog
from core import progress
from core.paths import lp
from core.runner import problem_dir
from tests.pg_helpers import FIX_DRILLS, FIX_GROUPS, fixture_dir, read, temp_copy_of_fixture, write

REF_LINE = "return len(set(nums))"
VAR_REF_LINE = "Counter(nums).values()"


class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="pgapi_"))
        cls.patches = [
            mock.patch.object(catalog, "DRILLS_ROOT", FIX_DRILLS),
            mock.patch.object(catalog, "GROUPS_FILE", FIX_GROUPS),
            mock.patch.object(progress, "DRILL_FILE", cls.tmp / "drill_progress.json"),
            mock.patch.object(progress, "FILE", cls.tmp / "progress.json"),
            mock.patch.object(api, "WORK_ROOT", cls.tmp / "work"),
        ]
        for p in cls.patches:
            p.start()
        catalog.reset_cache()
        cls.srv = ThreadingHTTPServer(("127.0.0.1", 0), app.Handler)
        cls.port = cls.srv.server_address[1]
        cls.thread = threading.Thread(target=cls.srv.serve_forever, daemon=True)
        cls.thread.start()
        # problem 1 run writes my_solution.py into the problem folder: snapshot and restore it
        cls.p1 = lp(problem_dir(1) / "my_solution.py")
        cls.p1_before = cls.p1.read_bytes() if cls.p1.exists() else None

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()
        for p in cls.patches:
            p.stop()
        catalog.reset_cache()
        if cls.p1_before is None:
            if cls.p1.exists():
                cls.p1.unlink()
        else:
            cls.p1.write_bytes(cls.p1_before)
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def setUp(self):
        for f in (self.tmp / "drill_progress.json", self.tmp / "progress.json"):
            if f.exists():
                f.unlink()
        shutil.rmtree(self.tmp / "work", ignore_errors=True)
        catalog.reset_cache()

    # ------------------------------------------------------------------ helpers
    def req(self, method, path, body=None, headers=None, raw=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=60)
        h = {"Content-Type": "application/json"} if method == "POST" else {}
        h.update(headers or {})
        data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
        conn.request(method, path, body=data, headers=h)
        r = conn.getresponse()
        payload = r.read()
        conn.close()
        try:
            js = json.loads(payload)
        except ValueError:
            js = None
        return r.status, js, payload, r

    def raw(self, request_bytes):
        s = socket.create_connection(("127.0.0.1", self.port), timeout=30)
        s.sendall(request_bytes)
        data = b""
        while True:
            chunk = s.recv(65536)
            if not chunk:
                break
            data += chunk
        s.close()
        head, _, body = data.partition(b"\r\n\r\n")
        return int(head.split()[1]), body

    def post(self, path, body, **kw):
        return self.req("POST", path, body, **kw)

    def starter(self, did="fxa-func", name="starter.py"):
        return read(fixture_dir(did) / name)

    def reference(self, did="fxa-func"):
        return read(fixture_dir(did) / "reference.py")

    # ------------------------------------------------------------------ catalog / detail
    def test_catalog(self):
        st, js, _, _ = self.req("GET", "/api/playground/catalog")
        self.assertEqual(st, 200)
        self.assertEqual(len(js["drills"]), 7)
        self.assertEqual(js["warnings"], [])
        self.assertEqual([t["id"] for t in js["tracks"]], ["ds", "patterns"])
        self.assertEqual(js["tracks"][0]["topics"], [{"name": "Fixture", "groups": ["FXA", "FXB"]}])
        self.assertEqual(js["groups"]["FXA"]["total"], 3)
        self.assertEqual(js["groups"]["FXA"]["by_level"]["variation"]["total"], 1)
        d = {x["id"]: x for x in js["drills"]}
        self.assertIs(d["fxa-func"]["has_variation"], True)
        self.assertIs(d["fxa-class"]["has_variation"], False)
        self.assertEqual(d["fxa-func"]["levels_passed"], [])
        self.assertEqual([x["id"] for x in js["drills"]][:3], ["fxa-func", "fxa-class", "fxa-inplace"])

    def test_drill_detail_has_no_reference(self):
        st, js, payload, _ = self.req("GET", "/api/playground/drill/fxa-func")
        self.assertEqual(st, 200)
        text = payload.decode()
        self.assertNotIn(REF_LINE, text)
        self.assertNotIn(VAR_REF_LINE, text)
        self.assertEqual(set(js["starters"]), {"skeleton", "template", "variation"})
        self.assertEqual(js["random_cases"], 100)
        self.assertEqual(js["variation"]["entry"], "count_repeated")
        self.assertEqual(set(js["work"]), {"skeleton", "template", "variation"})
        self.assertIn("## Goal", js["statement"])
        self.assertTrue(all(r["id"] for r in js["related"]))
        hash_ids = [p["id"] for p in api._index() if p["pattern_code"] == "HASH"]
        self.assertEqual(sorted(r["id"] for r in js["related"]), sorted(hash_ids))

    def test_drill_without_variation(self):
        st, js, _, _ = self.req("GET", "/api/playground/drill/fxa-class")
        self.assertEqual(st, 200)
        self.assertNotIn("variation", js["starters"])
        self.assertIsNone(js["variation"])
        self.assertEqual(set(js["work"]), {"skeleton", "template"})
        self.assertEqual(js["methods"], ["add", "get", "discard"])
        self.assertIsNone(js["params"])

    def test_json_404s(self):
        for method, path in [("GET", "/api/playground/drill/nope-nope"), ("GET", "/api/playground/drill/Foo_Bar"),
                             ("GET", "/api/nope"), ("POST", "/api/nope"),
                             ("POST", "/api/playground/drill/Foo_Bar/run")]:
            with self.subTest(path=path):
                st, js, _, r = self.req(method, path, {"level": "template", "code": "x"} if method == "POST" else None)
                self.assertEqual(st, 404)
                self.assertIn("error", js)
                self.assertTrue(r.getheader("Content-Type").startswith("application/json"))

    # ------------------------------------------------------------------ validation (§7.3)
    def test_400_matrix(self):
        base = {"level": "template", "code": "def count_distinct(nums):\n    return 0\n"}
        sub = "/api/playground/drill/fxa-func/submit"
        run = "/api/playground/drill/fxa-func/run"
        cases = [
            (sub, {**base, "level": "expert"}, "level must be one of"),
            (sub, {"level": "template"}, "code is required"),
            (sub, {**base, "code": 5}, "code is required"),
            (sub, {**base, "code": "x" * 204801}, "code exceeds 200 KB"),
            (sub, {**base, "seed": "x"}, "seed must be"),
            (sub, {**base, "seed": -1}, "seed must be"),
            (sub, {**base, "seed": 2**63}, "seed must be"),
            (sub, {**base, "seed": "12a"}, "seed must be"),
            (sub, {**base, "seed": "-1"}, "seed must be"),
            (sub, {**base, "seed": True}, "seed must be"),
            (sub, {**base, "seed": 1.5}, "seed must be"),
            (sub, {**base, "count": 0}, "count must be"),
            (sub, {**base, "count": 201}, "count must be"),
            (sub, {**base, "count": True}, "count must be"),
            (sub, {**base, "elapsed_s": -3}, "elapsed_s must be"),
            (run, {**base, "cases": "nope"}, "cases must be a list"),
            (run, {**base, "cases": []}, "cases must be a list"),
            (run, {**base, "cases": [{"nums": [1]}] * 21}, "cases must be a list"),
            (run, {**base, "cases": [{"nums": [1]}, {"numz": [1]}]}, "case 2:"),
            (run, {**base, "cases": [{"nums": list(range(20000))}]}, "case 1: larger than 64 KB"),
            (run, {**base, "level": "variation", "cases": [{"nums": [1], "x": 2}]}, "case 1:"),
        ]
        for path, body, needle in cases:
            with self.subTest(needle=needle, body=str(body)[:80]):
                st, js, _, _ = self.post(path, body)
                self.assertEqual(st, 400, js)
                self.assertIn(needle, js["error"])
        st, js, _, _ = self.post(sub, [1, 2])
        self.assertEqual((st, js["error"]), (400, "body must be a JSON object"))

    def test_class_case_shape(self):
        run = "/api/playground/drill/fxa-class/run"
        code = self.reference("fxa-class")
        bad = [{"ops": ["Nope"], "args": [[]]}, {"ops": ["KeyCounter", "pop"], "args": [[], []]},
               {"ops": ["KeyCounter"], "args": []}, {"ops": ["KeyCounter"], "args": [[]], "extra": 1},
               {"ops": ["KeyCounter"] + ["get"] * 2000, "args": [[]] + [["a"]] * 2000}]
        for c in bad:
            st, js, _, _ = self.post(run, {"level": "template", "code": code, "cases": [c]})
            self.assertEqual(st, 400, js)
        st, js, _, _ = self.post(run, {"level": "template", "code": code,
                                       "cases": [{"ops": ["KeyCounter", "add", "get"], "args": [[], ["q"], ["q"]]}]})
        self.assertEqual(st, 200)
        self.assertEqual(js["status"], "accepted")
        self.assertEqual(js["cases"][0]["expected"], [None, None, 1])

    def test_submit_only_fields_ignored_elsewhere(self):
        junk = {"seed": "x", "count": -5, "elapsed_s": "z"}
        st, js, _, _ = self.post("/api/playground/drill/fxa-func/run", {"level": "template", "code": "x = 1\n", **junk})
        self.assertEqual(st, 200)
        self.assertEqual(js["status"], "compile_error")
        st, js, _, _ = self.post("/api/playground/drill/fxa-func/save", {"level": "template", "code": "x\n", **junk})
        self.assertEqual(st, 200)
        self.assertTrue(js["ok"])
        st, js, _, _ = self.post("/api/playground/drill/fxa-func/reference", {"level": "template", **junk, "cases": 3})
        self.assertEqual(st, 200)

    def test_seed_string_accepted(self):
        st, js, _, _ = self.post("/api/playground/drill/fxa-func/submit",
                                 {"level": "template", "code": self.reference(), "seed": "123", "count": 5})
        self.assertEqual(st, 200)
        self.assertEqual((js["status"], js["base_seed"], js["total"]), ("accepted", 123, 7))
        self.assertNotIn("sample_mismatch", js)

    # ------------------------------------------------------------------ guard (§7.4, AC30)
    def test_guard_403_on_drill_submit_and_problem_run(self):
        good = {"level": "template", "code": self.reference()}
        p1_ref = read(problem_dir(1) / "reference.py")
        p1_mtime = self.p1.stat().st_mtime_ns if self.p1.exists() else None
        for path, body in [("/api/playground/drill/fxa-func/submit", good),
                           ("/api/problem/1/run", {"code": p1_ref})]:
            for headers, needle in [({"Content-Type": "text/plain"}, "Content-Type"),
                                    ({"Content-Type": "application/x-www-form-urlencoded"}, "Content-Type"),
                                    ({"Origin": "http://evil.example"}, "forbidden origin"),
                                    ({"Origin": "null"}, "forbidden origin"),
                                    ({"Host": "evil.example"}, "forbidden host"),
                                    ({"Host": f"evil.example:{self.port}"}, "forbidden host")]:
                with self.subTest(path=path, headers=headers):
                    st, js, _, _ = self.post(path, body, headers=headers)
                    self.assertEqual(st, 403)
                    self.assertIn(needle, js["error"])
        self.assertEqual(progress.load_drills(), {})                    # nothing executed / recorded
        self.assertFalse((self.tmp / "work").exists())
        self.assertEqual(self.p1.stat().st_mtime_ns if self.p1.exists() else None, p1_mtime)

    def test_same_origin_allowed(self):
        for headers in ({"Origin": f"http://127.0.0.1:{self.port}"}, {"Origin": f"http://localhost:{self.port}",
                                                                       "Host": f"localhost:{self.port}"},
                        {"Content-Type": "application/json; charset=utf-8"}):
            st, js, _, _ = self.post("/api/playground/drill/fxa-func/save", {"level": "template", "code": "x"},
                                     headers=headers)
            self.assertEqual(st, 200, js)

    def test_problem_1_reference_still_runs(self):
        st, js, _, _ = self.post("/api/problem/1/run", {"code": read(problem_dir(1) / "reference.py")})
        self.assertEqual(st, 200)
        self.assertEqual(js["status"], "ok")
        self.assertEqual(js["passed"], js["total"])

    def test_body_limits(self):
        host = f"127.0.0.1:{self.port}".encode()
        st, body = self.raw(b"POST /api/playground/drill/fxa-func/save HTTP/1.1\r\nHost: " + host +
                            b"\r\nContent-Type: application/json\r\nContent-Length: 3000000\r\nConnection: close\r\n\r\n{}")
        self.assertEqual(st, 413)
        self.assertIn(b"too large", body)
        st, body = self.raw(b"POST /api/playground/drill/fxa-func/save HTTP/1.1\r\nHost: " + host +
                            b"\r\nContent-Type: application/json\r\nContent-Length: abc\r\nConnection: close\r\n\r\n{}")
        self.assertEqual(st, 400)
        self.assertEqual(json.loads(body), {"error": "invalid Content-Length"})
        st, js, _, _ = self.post("/api/playground/drill/fxa-func/save", None, raw=b"{bad json")
        self.assertEqual((st, js["error"]), (400, "invalid JSON body"))

    def test_static(self):
        st, _, payload, r = self.req("GET", "/%00x")
        self.assertEqual(st, 404)
        st, _, _, _ = self.req("GET", "/..%2fapp.py")
        self.assertEqual(st, 404)
        st, _, payload, r = self.req("GET", "/")
        self.assertEqual(st, 200)
        self.assertEqual(r.getheader("Cache-Control"), "no-store")

    def test_vendor_static_cached(self):
        if not lp(app.STATIC / "vendor" / "monaco-editor-0.52.2" / "min" / "vs" / "loader.js").is_file():
            self.skipTest("Monaco not vendored")
        st, _, _, r = self.req("GET", "/vendor/monaco-editor-0.52.2/min/vs/loader.js")
        self.assertEqual(st, 200)
        self.assertTrue(r.getheader("Content-Type").startswith("text/javascript"))
        self.assertEqual(r.getheader("Cache-Control"), "public, max-age=31536000, immutable")

    # ------------------------------------------------------------------ progress semantics
    def test_run_does_not_record_submit_does(self):
        st, js, _, _ = self.post("/api/playground/drill/fxa-func/run", {"level": "template", "code": self.starter()})
        self.assertEqual(st, 200)
        self.assertEqual(js["status"], "wrong_answer")
        self.assertEqual(len(js["cases"]), 2)
        self.assertNotIn("progress", js)
        self.assertEqual(progress.load_drills(), {})
        st, js, _, _ = self.post("/api/playground/drill/fxa-func/submit", {"level": "template", "code": self.starter()})
        self.assertEqual(js["progress"]["attempts"], 1)
        st, js, _, _ = self.post("/api/playground/drill/fxa-func/submit",
                                 {"level": "skeleton", "code": self.reference(), "count": 10, "elapsed_s": 12})
        self.assertEqual(js["status"], "accepted")
        e = js["progress"]
        self.assertEqual((e["attempts"], e["passes"], e["status"]), (2, 1, "passed"))
        self.assertTrue(e["levels_passed"]["skeleton"])
        st, cat, _, _ = self.req("GET", "/api/playground/catalog")
        row = next(d for d in cat["drills"] if d["id"] == "fxa-func")
        self.assertEqual(row["levels_passed"], ["skeleton"])
        self.assertEqual(cat["groups"]["FXA"]["passed"], 1)
        st, pr, _, _ = self.req("GET", "/api/playground/progress")
        self.assertEqual(pr["drills"]["fxa-func"]["passes"], 1)
        st, stats, _, _ = self.req("GET", "/api/stats")
        self.assertEqual(stats["total"], 393)
        self.assertEqual(stats["playground"]["drills_passed"], 1)
        self.assertEqual(stats["playground"]["drills_total"], 7)
        self.assertEqual(stats["solved"], 0)
        self.assertTrue(any(v["runs"] >= 2 for v in stats["activity"].values()))

    def test_reference_reveal(self):
        st, js, _, _ = self.post("/api/playground/drill/fxa-func/reference", {"level": "variation"})
        self.assertEqual(st, 200)
        self.assertIn(VAR_REF_LINE, js["code"])
        self.assertIs(js["progress"]["reference_revealed"], True)
        st, js, _, _ = self.post("/api/playground/drill/fxa-func/reference", {"level": "skeleton"})
        self.assertIn(REF_LINE, js["code"])
        self.assertEqual(js["progress"]["revealed_levels"], ["variation", "skeleton"])
        st, d, _, _ = self.req("GET", "/api/playground/drill/fxa-func")
        self.assertIs(d["progress"]["reference_revealed"], True)

    def test_reveal_progress_error(self):
        with mock.patch.object(progress, "mark_reference_revealed", side_effect=OSError("disk full")):
            st, js, _, _ = self.post("/api/playground/drill/fxa-func/reference", {"level": "template"})
        self.assertEqual(st, 200)
        self.assertIn(REF_LINE, js["code"])
        self.assertIsNone(js["progress"])
        self.assertEqual(js["progress_error"], "disk full")

    def test_submit_progress_error(self):
        with mock.patch.object(progress, "record_drill_submit", side_effect=OSError("disk full")):
            st, js, _, _ = self.post("/api/playground/drill/fxa-func/submit",
                                     {"level": "template", "code": self.reference(), "count": 3})
        self.assertEqual(st, 200)
        self.assertEqual(js["status"], "accepted")
        self.assertIsNone(js["progress"])
        self.assertEqual(js["progress_error"], "disk full")

    def test_internal_error_not_recorded(self):
        with temp_copy_of_fixture() as (droot, gfile):
            write(droot / "ds" / "fxa" / "fxa-func" / "reference.py", "def count_distinct(nums):\n    raise ValueError('bug')\n")
            with mock.patch.object(catalog, "DRILLS_ROOT", droot):
                catalog.reset_cache()
                st, js, _, _ = self.post("/api/playground/drill/fxa-func/submit",
                                         {"level": "template", "code": self.reference(), "count": 3})
                catalog.reset_cache()
        self.assertEqual(st, 200)
        self.assertEqual(js["status"], "internal_error")
        self.assertNotIn("progress", js)
        self.assertEqual(progress.load_drills(), {})

    def test_busy_is_503(self):
        with mock.patch.object(api, "run_drill", side_effect=api.Busy("busy")):
            st, js, _, _ = self.post("/api/playground/drill/fxa-func/run", {"level": "template", "code": "x"})
        self.assertEqual(st, 503)
        self.assertIn("Too many runs", js["error"])

    # ------------------------------------------------------------------ work storage
    def test_save_and_work_in_detail(self):
        st, js, _, _ = self.post("/api/playground/drill/fxa-func/save", {"level": "skeleton", "code": "# mine\n"})
        self.assertEqual(st, 200)
        self.assertIsInstance(js["saved_at"], int)
        st, d, _, _ = self.req("GET", "/api/playground/drill/fxa-func")
        self.assertEqual(d["work"]["skeleton"]["code"], "# mine\n")
        self.assertIsNone(d["work"]["template"])

    def test_invalid_run_does_not_overwrite_work(self):
        self.post("/api/playground/drill/fxa-func/save", {"level": "template", "code": "# keep me\n"})
        st, _, _, _ = self.post("/api/playground/drill/fxa-func/run",
                                {"level": "template", "code": "# overwrite?\n", "cases": "bad"})
        self.assertEqual(st, 400)
        self.assertEqual(read(self.tmp / "work" / "fxa-func" / "template.py"), "# keep me\n")
        st, _, _, _ = self.post("/api/playground/drill/fxa-func/run", {"level": "template", "code": "# saved\n"})
        self.assertEqual(st, 200)
        self.assertEqual(read(self.tmp / "work" / "fxa-func" / "template.py"), "# saved\n")

    def test_save_error_is_non_fatal(self):
        blocker = self.tmp / "blocker.txt"
        blocker.write_text("x", encoding="utf-8")
        with mock.patch.object(api, "WORK_ROOT", blocker / "work"):
            st, js, _, _ = self.post("/api/playground/drill/fxa-func/run", {"level": "template", "code": self.reference()})
            self.assertEqual(st, 200)
            self.assertEqual(js["status"], "accepted")
            self.assertIn("save_error", js)
            st, js, _, _ = self.post("/api/playground/drill/fxa-func/submit",
                                     {"level": "template", "code": self.reference(), "count": 3})
            self.assertEqual((st, js["status"]), (200, "accepted"))
            self.assertIn("save_error", js)
            st, js, _, _ = self.post("/api/playground/drill/fxa-func/save", {"level": "template", "code": "x"})
            self.assertEqual(st, 500)
            self.assertIn("save failed", js["error"])

    # ------------------------------------------------------------------ catalog failures (§11)
    def test_missing_groups_file(self):
        with mock.patch.object(catalog, "GROUPS_FILE", self.tmp / "missing.json"):
            catalog.reset_cache()
            st, js, _, _ = self.req("GET", "/api/stats")
            self.assertEqual(st, 200)
            self.assertIsNone(js["playground"])
            self.assertEqual(js["total"], 393)
            for path in ("/api/playground/catalog", "/api/playground/drill/fxa-func"):
                st, js, _, _ = self.req("GET", path)
                self.assertEqual(st, 500, path)
                self.assertIn("playground catalog unavailable", js["error"])
        catalog.reset_cache()

    def test_invalid_groups_file(self):
        bad = self.tmp / "bad_groups.json"
        bad.write_text("{nope", encoding="utf-8")
        with mock.patch.object(catalog, "GROUPS_FILE", bad):
            catalog.reset_cache()
            st, js, _, _ = self.req("GET", "/api/playground/catalog")
            self.assertEqual(st, 500)
            self.assertIn("error", js)
        catalog.reset_cache()

    def test_missing_drills_root(self):
        with mock.patch.object(catalog, "DRILLS_ROOT", self.tmp / "no_drills_here"):
            catalog.reset_cache()
            st, js, _, _ = self.req("GET", "/api/playground/catalog")
            self.assertEqual(st, 200)
            self.assertEqual(js["drills"], [])
            self.assertIn("playground/drills/ not found", js["warnings"])
            self.assertEqual(js["groups"]["FXA"]["total"], 0)
        catalog.reset_cache()


if __name__ == "__main__":
    unittest.main()
