import contextlib
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from core import progress


class DrillProgressTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pgprog_"))
        self.p1 = mock.patch.object(progress, "DRILL_FILE", self.tmp / "drill_progress.json")
        self.p2 = mock.patch.object(progress, "FILE", self.tmp / "progress.json")
        self.p1.start()
        self.p2.start()
        progress._drill_warned = False

    def tearDown(self):
        self.p1.stop()
        self.p2.stop()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_missing_file_is_empty(self):
        self.assertEqual(progress.load_drills(), {})

    def test_fail_then_pass(self):
        e = progress.record_drill_submit("d-one", "skeleton", False, "wrong_answer", 3, 102, 77, elapsed_s=30)
        self.assertEqual((e["status"], e["attempts"], e["passes"]), ("attempted", 1, 0))
        e = progress.record_drill_submit("d-one", "skeleton", True, "accepted", 102, 102, 78, elapsed_s=40)
        self.assertEqual((e["status"], e["attempts"], e["passes"]), ("passed", 2, 1))
        self.assertTrue(e["levels_passed"]["skeleton"])
        self.assertIsNone(e["levels_passed"]["template"])
        self.assertTrue(e["first_pass_at"] and e["last_attempt"] and e["first_seen"])
        self.assertEqual(e["time_spent_s"], 70)
        self.assertEqual([h["ok"] for h in e["history"]], [False, True])
        self.assertEqual(e["history"][1]["seed"], 78)
        disk = json.loads((self.tmp / "drill_progress.json").read_text(encoding="utf-8"))
        self.assertEqual(disk["version"], 1)
        self.assertEqual(disk["drills"]["d-one"]["attempts"], 2)
        self.assertEqual(progress.load_drills()["d-one"]["passes"], 1)

    def test_fail_after_pass_keeps_passed(self):
        progress.record_drill_submit("d", "template", True, "accepted", 1, 1, 1)
        e = progress.record_drill_submit("d", "template", False, "timeout", 0, 1, 2)
        self.assertEqual(e["status"], "passed")
        first = e["levels_passed"]["template"]
        e = progress.record_drill_submit("d", "template", True, "accepted", 1, 1, 3)
        self.assertEqual(e["levels_passed"]["template"], first)

    def test_history_capped(self):
        for i in range(60):
            e = progress.record_drill_submit("d", "template", False, "wrong_answer", 0, 1, i)
        self.assertEqual(len(e["history"]), 50)
        self.assertEqual(e["history"][-1]["seed"], 59)
        self.assertEqual(e["attempts"], 60)

    def test_replace_retries_transient_permission_error(self):
        real = progress.os.replace
        calls = []

        def flaky(src, dst):
            calls.append(1)
            if len(calls) < 3:
                raise PermissionError(5, "Access is denied")
            return real(src, dst)
        with mock.patch.object(progress.os, "replace", side_effect=flaky), \
                mock.patch.object(progress, "_REPLACE_DELAY_S", 0):
            e = progress.record_drill_submit("d", "template", True, "accepted", 1, 1, 1)
        self.assertEqual(len(calls), 3)
        self.assertEqual(e["passes"], 1)
        self.assertEqual(progress.load_drills()["d"]["passes"], 1)

    def test_replace_gives_up_after_retries(self):
        with mock.patch.object(progress.os, "replace", side_effect=PermissionError(5, "Access is denied")) as m, \
                mock.patch.object(progress, "_REPLACE_DELAY_S", 0):
            with self.assertRaises(OSError):
                progress.record_drill_submit("d", "template", True, "accepted", 1, 1, 1)
        self.assertEqual(m.call_count, progress._REPLACE_TRIES)
        self.assertEqual(progress.load_drills(), {})

    def test_reveal(self):
        progress.record_drill_submit("d", "template", False, "wrong_answer", 0, 1, 1)
        e = progress.mark_reference_revealed("d", "template")
        self.assertTrue(e["reference_revealed"])
        self.assertEqual(e["revealed_levels"], ["template"])
        self.assertEqual(e["attempts"], 1)
        e = progress.mark_reference_revealed("new-drill", "variation")
        self.assertEqual((e["attempts"], e["status"]), (0, "todo"))

    def test_problem_progress_untouched(self):
        progress.record_run(1, 2, 2, 10)
        before = (self.tmp / "progress.json").read_text(encoding="utf-8")
        progress.record_drill_submit("d", "template", True, "accepted", 1, 1, 1)
        self.assertEqual((self.tmp / "progress.json").read_text(encoding="utf-8"), before)
        self.assertEqual(list(progress.load()), ["1"])
        self.assertEqual(progress.load()["1"]["status"], "solved")

    def test_wrong_shapes_tolerated(self):
        for content in ["[]", '{"drills": []}', '{"version": 1}', "{not json", '"str"', b"\xff\xfe\x00bad"]:
            with self.subTest(content=content):
                f = self.tmp / "drill_progress.json"
                if isinstance(content, bytes):
                    f.write_bytes(content)
                else:
                    f.write_text(content, encoding="utf-8")
                progress._drill_warned = False
                err = io.StringIO()
                with contextlib.redirect_stderr(err):
                    self.assertEqual(progress.load_drills(), {})
                    self.assertEqual(progress.load_drills(), {})
                self.assertEqual(err.getvalue().count("treating as empty"), 1)
                e = progress.record_drill_submit("d", "template", True, "accepted", 1, 1, 1)
                self.assertEqual(e["attempts"], 1)
                f.unlink()

    def test_non_dict_entries_dropped(self):
        (self.tmp / "drill_progress.json").write_text('{"version": 1, "drills": {"a": 3, "b": {"passes": 1}}}',
                                                      encoding="utf-8")
        self.assertEqual(progress.load_drills(), {"b": {"passes": 1}})


if __name__ == "__main__":
    unittest.main()
