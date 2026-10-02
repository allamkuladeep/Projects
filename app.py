"""DSA Practice - a local, Python-only LeetCode-style trainer for the FAANG + Microsoft problem list.

Zero dependencies (standard library only).  Python 3.9+.

    python app.py              # open http://127.0.0.1:5000
    python app.py --port 8080
"""
import argparse
import json
import mimetypes
import posixpath
import re
import sys
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs, unquote

from core import progress
from core.paths import lp
from core.runner import run_tests, problem_dir
import playground.api
import playground.catalog

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
STATIC = ROOT / "static"

INDEX = {p["id"]: p for p in json.loads((DATA / "index.json").read_text(encoding="utf-8"))}
PATTERNS = json.loads((DATA / "patterns.json").read_text(encoding="utf-8"))
COMPANIES = ["google", "amazon", "meta", "apple", "microsoft"]

# On Windows mimetypes reads the registry, where .js can map to text/plain (Monaco workers need JS).
mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("text/css", ".css")
mimetypes.add_type("font/ttf", ".ttf")
mimetypes.add_type("application/json", ".json")

MAX_BODY = 2 * 1024 * 1024
VENDOR_CACHE = "public, max-age=31536000, immutable"


# ----------------------------------------------------------------------------- helpers
def has_tests(pid):
    try:
        return (problem_dir(pid) / "tests.json").exists()
    except FileNotFoundError:
        return False


def read(pdir, name, default=""):
    f = pdir / name
    return f.read_text(encoding="utf-8") if f.exists() else default


def static_rel(path):
    """Safe static-relative path for a URL path, or None (-> 404). Never relies on resolve() (see core.paths)."""
    path = "/index.html" if path in ("", "/") else path
    rel = posixpath.normpath(unquote(path).lstrip("/"))
    if (rel in ("", ".") or rel.startswith("..") or posixpath.isabs(rel)
            or "\\" in rel or ":" in rel or "\x00" in rel):
        return None
    return rel


# ----------------------------------------------------------------------------- API handlers
def api_problems(q):
    prog = progress.load()
    out = []
    for p in INDEX.values():
        e = prog.get(str(p["id"]), {})
        out.append({**p, "has_tests": has_tests(p["id"]), "status": e.get("status", "todo"),
                    "attempts": e.get("attempts", 0), "confidence": e.get("confidence"),
                    "last_attempt": e.get("last_attempt")})
    return {"problems": out, "patterns": PATTERNS, "companies": COMPANIES}


def api_problem(pid):
    p = INDEX.get(pid)
    if not p:
        return {"error": "unknown problem"}, 404
    pdir = problem_dir(pid)
    meta = json.loads(read(pdir, "meta.json", "{}") or "{}")
    tests = json.loads(read(pdir, "tests.json", "[]") or "[]")
    samples = [t for t in tests if not t.get("hidden")][:3]
    prog = progress.load().get(str(pid), {})
    return {
        **p, "statement": read(pdir, "problem.md"), "template": read(pdir, "solution.py"),
        "hints": meta.get("hints", []), "complexity": meta.get("complexity", ""),
        "has_reference": (pdir / "reference.py").exists(), "has_tests": bool(tests),
        "samples": samples, "n_tests": len(tests), "progress": prog,
        "user_code": read(pdir, "my_solution.py"), "folder": pdir.name,
    }


def api_reference(pid):
    pdir = problem_dir(pid)
    return {"code": read(pdir, "reference.py", "# No reference solution yet for this problem.\n# Add reference.py in the problem folder if you want one.")}


def api_run(pid, body):
    code = body.get("code", "")
    elapsed = int(body.get("elapsed_s", 0))
    pdir = problem_dir(pid)
    (pdir / "my_solution.py").write_text(code, encoding="utf-8")   # your work is always saved
    t0 = time.perf_counter()
    res = run_tests(pid, code)
    res["wall_ms"] = round((time.perf_counter() - t0) * 1000)
    if res.get("status") == "ok":
        res["progress"] = progress.record_run(pid, res["passed"], res["total"], elapsed)
    elif res.get("status") in ("timeout", "error"):
        res["progress"] = progress.record_run(pid, 0, 1, elapsed)
    return res


def api_save(pid, body):
    pdir = problem_dir(pid)
    if "code" in body:
        (pdir / "my_solution.py").write_text(body["code"], encoding="utf-8")
    fields = {k: body[k] for k in ("status", "notes", "confidence") if k in body}
    e = progress.update(pid, **fields) if fields else progress.load().get(str(pid), {})
    return {"ok": True, "progress": e}


def api_stats(q):
    prog = progress.load()
    by_pattern, by_tier, by_diff = {}, {}, {}
    by_company = {c: {"total": 0, "solved": 0} for c in COMPANIES}
    solved_total = 0
    for p in INDEX.values():
        st = prog.get(str(p["id"]), {}).get("status", "todo")
        solved = st in ("solved", "review")
        solved_total += solved
        bp = by_pattern.setdefault(p["pattern"], {"topic": p["topic"], "total": 0, "solved": 0, "attempted": 0})
        bp["total"] += 1; bp["solved"] += solved; bp["attempted"] += st == "attempted"
        for c in p["companies"]:
            by_company[c]["total"] += 1; by_company[c]["solved"] += solved
        bt = by_tier.setdefault(str(p["tier"]), {"total": 0, "solved": 0}); bt["total"] += 1; bt["solved"] += solved
        bd = by_diff.setdefault(p["difficulty"], {"total": 0, "solved": 0}); bd["total"] += 1; bd["solved"] += solved
    days = {}
    for e in prog.values():
        for h in e.get("history", []):
            d = h["at"][:10]
            days.setdefault(d, {"runs": 0, "passed": 0})
            days[d]["runs"] += 1; days[d]["passed"] += int(h["ok"])
    # drill activity joins the heat map (load_drills never raises: missing/corrupt -> {})
    for e in progress.load_drills().values():
        for h in e.get("history", []) if type(e.get("history")) is list else []:
            if type(h) is not dict or type(h.get("at")) is not str:
                continue
            d = h["at"][:10]
            days.setdefault(d, {"runs": 0, "passed": 0})
            days[d]["runs"] += 1; days[d]["passed"] += int(bool(h.get("ok")))
    try:
        pg = playground.api.stats_section()
    except Exception as e:
        print(f"[playground] stats unavailable: {e}", file=sys.stderr, flush=True)
        pg = None
    return {"total": len(INDEX), "solved": solved_total, "with_tests": sum(has_tests(i) for i in INDEX),
            "by_pattern": by_pattern, "by_company": by_company, "by_tier": by_tier, "by_difficulty": by_diff,
            "activity": days, "time_spent_s": sum(e.get("time_spent_s", 0) for e in prog.values()),
            "playground": pg}


def api_next(q):
    """What to do next: items marked for review / low confidence first, then unsolved by tier & score."""
    prog = progress.load()
    company = (q.get("company") or [None])[0]
    cands = [p for p in INDEX.values() if has_tests(p["id"]) and (not company or company in p["companies"])]
    st = lambda p: prog.get(str(p["id"]), {})
    todo = sorted([p for p in cands if st(p).get("status", "todo") in ("todo", "attempted")], key=lambda p: (p["tier"], -p["score"]))
    review = [p for p in cands if st(p).get("status") == "review" or st(p).get("confidence") == 1]
    return {"review": review[:5], "next": todo[:10]}


PG = playground.api
DID = r"([^/]+)"
ROUTES = [
    ("GET", re.compile(r"^/api/problems$"), lambda m, q, b: api_problems(q)),
    ("GET", re.compile(r"^/api/problem/(\d+)$"), lambda m, q, b: api_problem(int(m.group(1)))),
    ("GET", re.compile(r"^/api/problem/(\d+)/reference$"), lambda m, q, b: api_reference(int(m.group(1)))),
    ("POST", re.compile(r"^/api/problem/(\d+)/run$"), lambda m, q, b: api_run(int(m.group(1)), b)),
    ("POST", re.compile(r"^/api/problem/(\d+)/save$"), lambda m, q, b: api_save(int(m.group(1)), b)),
    ("GET", re.compile(r"^/api/stats$"), lambda m, q, b: api_stats(q)),
    ("GET", re.compile(r"^/api/next$"), lambda m, q, b: api_next(q)),
    # Technique Playground
    ("GET", re.compile(r"^/api/playground/catalog$"), lambda m, q, b: PG.api_catalog(q)),
    ("GET", re.compile(r"^/api/playground/drill/" + DID + r"$"), lambda m, q, b: PG.api_drill(m.group(1))),
    ("POST", re.compile(r"^/api/playground/drill/" + DID + r"/reference$"), lambda m, q, b: PG.api_reference(m.group(1), b)),
    ("POST", re.compile(r"^/api/playground/drill/" + DID + r"/run$"), lambda m, q, b: PG.api_run(m.group(1), b)),
    ("POST", re.compile(r"^/api/playground/drill/" + DID + r"/submit$"), lambda m, q, b: PG.api_submit(m.group(1), b)),
    ("POST", re.compile(r"^/api/playground/drill/" + DID + r"/save$"), lambda m, q, b: PG.api_save(m.group(1), b)),
    ("GET", re.compile(r"^/api/playground/progress$"), lambda m, q, b: PG.api_progress(q)),
]


class Handler(BaseHTTPRequestHandler):
    server_version = "DSAPractice/1.0"

    def log_message(self, fmt, *args):   # quieter console
        if "/api/" in (args[0] if args and isinstance(args[0], str) else ""):
            return
        super().log_message(fmt, *args)

    def _send(self, code, payload, ctype="application/json", cache=None):
        data = payload if isinstance(payload, bytes) else json.dumps(payload, default=str).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", cache or "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _read_post_body(self):
        """POST guard (design §7.4), in order. Returns (body, None) or (None, (status, message))."""
        raw = self.headers.get("Content-Length")
        if raw is None or raw.strip() == "":
            n = 0
        else:
            try:
                n = int(raw)
            except ValueError:
                return None, (400, "invalid Content-Length")
            if n < 0:
                return None, (400, "invalid Content-Length")
        if n > MAX_BODY:
            return None, (413, "request body too large")
        ctype = (self.headers.get("Content-Type") or "").split(";", 1)[0].strip().lower()
        if ctype != "application/json":
            return None, (403, "Content-Type must be application/json")
        port = self.server.server_address[1]
        hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}
        if port == 80:
            hosts |= {"127.0.0.1", "localhost"}
        if (self.headers.get("Host") or "").strip().lower() not in hosts:
            return None, (403, "forbidden host")
        origin = self.headers.get("Origin")
        if origin is not None and origin.strip().lower() not in (f"http://127.0.0.1:{port}", f"http://localhost:{port}"):
            return None, (403, "forbidden origin")
        try:
            return json.loads(self.rfile.read(n) or b"{}"), None
        except ValueError:
            return None, (400, "invalid JSON body")

    def _dispatch(self, method):
        u = urlparse(self.path)
        q = parse_qs(u.query)
        body = {}
        if method == "POST":
            body, err = self._read_post_body()
            if err:
                return self._send(err[0], {"error": err[1]})
        for meth, rx, fn in ROUTES:
            m = rx.match(u.path)
            if m and meth == method:
                try:
                    res = fn(m, q, body)
                    if isinstance(res, tuple):
                        return self._send(res[1], res[0])
                    return self._send(200, res)
                except FileNotFoundError as e:
                    return self._send(404, {"error": str(e)})
                except Exception as e:  # surface errors to the UI instead of a blank 500
                    import traceback
                    return self._send(500, {"error": traceback.format_exc()[-3000:]})
        if u.path.startswith("/api/"):
            return self._send(404, {"error": "not found"})
        if method == "GET":
            return self._static(u.path)
        self._send(404, {"error": "not found"})

    def _static(self, path):
        rel = static_rel(path)
        f = lp(STATIC) / rel if rel is not None else None
        if f is None or not f.is_file():
            return self._send(404, b"not found", "text/plain")
        ctype = mimetypes.guess_type(rel)[0] or "application/octet-stream"
        cache = VENDOR_CACHE if rel.startswith("vendor/") else None
        self._send(200, f.read_bytes(), ctype + ("; charset=utf-8" if ctype.startswith("text/") or "javascript" in ctype else ""),
                   cache=cache)

    def do_GET(self):
        self._dispatch("GET")

    def do_POST(self):
        self._dispatch("POST")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=5000)
    ap.add_argument("--no-browser", action="store_true")
    a = ap.parse_args()
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), Handler)
    url = f"http://127.0.0.1:{a.port}"
    print(f"DSA Practice running at {url}   ({len(INDEX)} problems, {sum(has_tests(i) for i in INDEX)} with tests)  Ctrl+C to stop")
    try:
        cat = playground.catalog.get_catalog()
        print(f"Technique Playground: {len(cat.drills)} drills in {len(cat.groups)} groups")
        for w in cat.warnings:
            print(f"  [playground] warning: {w}")
    except Exception as e:
        print(f"[playground] catalog unavailable: {e}", file=sys.stderr)
    if not a.no_browser:
        try:
            webbrowser.open(url)
        except Exception:
            pass
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nbye")


if __name__ == "__main__":
    main()
