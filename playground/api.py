"""HTTP handlers for /api/playground/* (design §7). Wired into app.ROUTES; never imports app.

Every handler returns a dict (200) or (dict, status). Request problems raise ApiError, which the
`handler` decorator turns into {"error": ...}; CatalogError (groups.json/patterns.json unusable) -> 500.
"""
import functools
import json
import re
import sys
import threading
from pathlib import Path

from core import progress
from core.paths import lp
from core.runner import problem_dir
from playground import seeding
from playground.catalog import LEVELS, CatalogError, get_catalog, mastery
from playground.runner import Busy, run_drill
from playground.schema import COMPANIES, input_shape_error

ROOT = Path(__file__).resolve().parent.parent
WORK_ROOT = ROOT / "data" / "playground_work"
INDEX_FILE = ROOT / "data" / "index.json"

ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEED_STR_RE = re.compile(r"^\d{1,19}$")
MAX_CODE_BYTES = 204800
MAX_CASES = 20
MAX_CASE_BYTES = 65536
MAX_OPS = 2000


class ApiError(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status
        self.message = message


def handler(fn):
    @functools.wraps(fn)
    def wrap(*a, **k):
        try:
            return fn(*a, **k)
        except ApiError as e:
            return {"error": e.message}, e.status
        except CatalogError as e:          # raised by catalog.get_catalog() for any groups.json/patterns.json failure
            print(f"[playground] catalog unavailable: {e}", file=sys.stderr, flush=True)
            return {"error": f"playground catalog unavailable: {e}"}, 500
    return wrap


# ----------------------------------------------------------------------------- data helpers
_index_lock = threading.Lock()
_index_cache = {"rows": None}


def _index():
    with _index_lock:
        if _index_cache["rows"] is None:
            _index_cache["rows"] = json.loads(lp(INDEX_FILE).read_text(encoding="utf-8"))
        return _index_cache["rows"]


def _has_tests(pid):
    try:
        return (problem_dir(pid) / "tests.json").exists()
    except FileNotFoundError:
        return False


def _drill_or_404(did: str):
    d = get_catalog().drills.get(did) if isinstance(did, str) and ID_RE.fullmatch(did) else None
    if d is None:
        raise ApiError(404, "unknown drill")
    return d


def _read_opt(p):
    p = lp(p)
    return p.read_text(encoding="utf-8") if p.is_file() else ""


def _work_file(did, level):
    return lp(WORK_ROOT / did / f"{level}.py")


def _save_work(did, level, code):
    f = _work_file(did, level)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(code, encoding="utf-8")
    return int(f.stat().st_mtime * 1000)


def _work(d):
    out = {}
    for L in d.levels:
        f = _work_file(d.id, L)
        try:
            out[L] = {"code": f.read_text(encoding="utf-8"), "saved_at": int(f.stat().st_mtime * 1000)} if f.is_file() else None
        except OSError:
            out[L] = None
    return out


# ----------------------------------------------------------------------------- validation (§7.3)
def _obj(body):
    if type(body) is not dict:
        raise ApiError(400, "body must be a JSON object")
    return body


def _level(d, body):
    lv = body.get("level")
    if type(lv) is not str or lv not in d.levels:
        raise ApiError(400, f"level must be one of {d.levels}")
    return lv


def _code(body):
    code = body.get("code")
    if type(code) is not str:
        raise ApiError(400, "code is required")
    if len(code.encode("utf-8")) > MAX_CODE_BYTES:
        raise ApiError(400, "code exceeds 200 KB")
    return code


def _cases(contract, body):
    if "cases" not in body or body["cases"] is None:
        return None
    cases = body["cases"]
    if type(cases) is not list or not (1 <= len(cases) <= MAX_CASES):
        raise ApiError(400, "cases must be a list of 1..20 testcases")
    for n, case in enumerate(cases, 1):
        try:
            size = len(json.dumps(case, allow_nan=False))
        except (TypeError, ValueError):
            raise ApiError(400, f"case {n}: not valid JSON")
        if size > MAX_CASE_BYTES:
            raise ApiError(400, f"case {n}: larger than 64 KB")
        reason = input_shape_error(contract, case)
        if reason is None and contract["kind"] == "class" and len(case["ops"]) > MAX_OPS:
            reason = f"at most {MAX_OPS} ops"
        if reason:
            raise ApiError(400, f"case {n}: {reason}")
    return cases


def _seed(body):
    if "seed" not in body or body["seed"] is None:
        return None
    s = body["seed"]
    if type(s) is str and SEED_STR_RE.fullmatch(s):
        s = int(s)
    if type(s) is not int or not (0 <= s <= seeding.MAX_SEED):
        raise ApiError(400, "seed must be an integer (or decimal string) in 0..2^63-1")
    return s


def _int_field(body, key, lo, hi, default):
    if key not in body or body[key] is None:
        return default
    v = body[key]
    if type(v) is not int or not (lo <= v <= hi):
        raise ApiError(400, f"{key} must be an integer in {lo}..{hi}")
    return v


def _save_before_run(d, level, code, res_extra):
    try:
        _save_work(d.id, level, code)
    except OSError as e:
        print(f"[playground] save failed drill={d.id} level={level}: {e}", file=sys.stderr, flush=True)
        res_extra["save_error"] = str(e)


def _execute(d, contract, level, code, mode, **kw):
    try:
        res = run_drill(d, contract, level, code, mode, **kw)
    except Busy:
        raise ApiError(503, "Too many runs in progress, try again")
    res.pop("sample_mismatch", None)
    return res


# ----------------------------------------------------------------------------- handlers
def _drill_row(d, e):
    e = e or {}
    lvp = e.get("levels_passed") if type(e.get("levels_passed")) is dict else {}
    s = d.spec
    return {"id": d.id, "title": s["title"], "track": d.track, "topic": d.topic, "group": d.group,
            "pattern_ids": s["pattern_ids"], "difficulty": s["difficulty"], "companies": s["companies"],
            "levels": d.levels, "order": s["order"], "has_variation": d.has_variation,
            "status": e.get("status", "todo"), "attempts": e.get("attempts", 0), "passes": e.get("passes", 0),
            "levels_passed": [L for L in LEVELS if lvp.get(L)],
            "reference_revealed": bool(e.get("reference_revealed", False))}


@handler
def api_catalog(q):
    cat = get_catalog()
    prog = progress.load_drills()
    m = mastery(cat, prog)
    tracks = []
    for t in cat.tracks:
        topics = []
        for gid, g in cat.groups.items():
            if g["track"] != t["id"]:
                continue
            tp = next((x for x in topics if x["name"] == g["topic"]), None)
            if tp is None:
                tp = {"name": g["topic"], "groups": []}
                topics.append(tp)
            tp["groups"].append(gid)
        tracks.append({"id": t["id"], "name": t["name"], "topics": topics})
    drill_ids = {gid: [] for gid in cat.groups}
    for d in cat.drills.values():
        drill_ids[d.group].append(d.id)
    groups = {}
    for gid, g in cat.groups.items():
        groups[gid] = {"id": gid, "track": g["track"], "topic": g["topic"], "name": g["name"],
                       "technique": g["technique"], "drill_ids": drill_ids[gid], "passed": m[gid]["passed"],
                       "total": m[gid]["total"], "by_level": m[gid]["by_level"]}
    return {"tracks": tracks, "groups": groups,
            "drills": [_drill_row(d, prog.get(d.id)) for d in cat.drills.values()],
            "companies": list(COMPANIES), "levels": list(LEVELS), "warnings": list(cat.warnings)}


def _related(pattern_ids):
    prog = progress.load()
    rows = [p for p in _index() if p.get("pattern_code") in pattern_ids]
    rows.sort(key=lambda p: (p.get("tier", 9), -(p.get("score") or 0)))
    return [{"id": p["id"], "title": p["title"], "difficulty": p["difficulty"], "tier": p.get("tier"),
             "status": prog.get(str(p["id"]), {}).get("status", "todo"), "has_tests": _has_tests(p["id"])}
            for p in rows]


def _contract_view(c):
    return {"kind": c["kind"], "entry": c["entry"], "params": c.get("params") if c["kind"] == "function" else None,
            "methods": c.get("methods") if c["kind"] == "class" else None,
            "samples": [{"input": s["input"], "output": s["output"]} for s in c["samples"]],
            "timeout_s": c.get("timeout_s", 10)}


@handler
def api_drill(did):
    d = _drill_or_404(did)
    s = d.spec
    g = get_catalog().groups[d.group]
    starters = {"skeleton": _read_opt(d.dir / "skeleton.py"), "template": _read_opt(d.dir / "starter.py")}
    variation = None
    if d.has_variation:
        v = s["variation"]
        starters["variation"] = _read_opt(d.dir / "variation" / "starter.py")
        variation = {"title": v["title"], "statement": _read_opt(d.dir / "variation" / "drill.md"),
                     "hints": v["hints"], "complexity": v["complexity"], **_contract_view(v)}
    out = {"id": d.id, "title": s["title"], "track": d.track, "topic": d.topic, "group": d.group,
           "group_name": g["name"], "technique": g["technique"], "pattern_ids": s["pattern_ids"],
           "difficulty": s["difficulty"], "companies": s["companies"], "levels": d.levels,
           "statement": _read_opt(d.dir / "drill.md"), "hints": s["hints"], "complexity": s["complexity"],
           **_contract_view(s), "random_cases": seeding.DEFAULT_COUNT, "starters": starters,
           "variation": variation, "work": _work(d), "progress": progress.load_drills().get(d.id),
           "related": _related(s["pattern_ids"])}
    return out


@handler
def api_reference(did, body):
    d = _drill_or_404(did)
    body = _obj(body)
    level = _level(d, body)
    path = d.dir / "variation" / "reference.py" if level == "variation" else d.dir / "reference.py"
    code = _read_opt(path)
    try:
        entry = progress.mark_reference_revealed(d.id, level)
        return {"level": level, "code": code, "progress": entry}
    except OSError as e:
        print(f"[playground] progress write failed drill={d.id}: {e}", file=sys.stderr, flush=True)
        return {"level": level, "code": code, "progress": None, "progress_error": str(e)}


@handler
def api_run(did, body):
    d = _drill_or_404(did)
    body = _obj(body)
    level = _level(d, body)
    code = _code(body)
    contract, c = d.contract(level)
    cases = _cases(c, body)
    extra = {}
    _save_before_run(d, level, code, extra)
    res = _execute(d, contract, level, code, "run", cases=cases)
    res.update(extra)
    return res


@handler
def api_submit(did, body):
    d = _drill_or_404(did)
    body = _obj(body)
    level = _level(d, body)
    code = _code(body)
    seed = _seed(body)
    count = _int_field(body, "count", 1, seeding.MAX_COUNT, seeding.DEFAULT_COUNT)
    elapsed = _int_field(body, "elapsed_s", 0, 86400, 0)
    contract, _c = d.contract(level)
    extra = {}
    _save_before_run(d, level, code, extra)
    res = _execute(d, contract, level, code, "submit", base_seed=seed, count=count)
    res.update(extra)
    if res.get("status") != "internal_error":
        try:
            res["progress"] = progress.record_drill_submit(
                d.id, level, res.get("status") == "accepted", res.get("status"), res.get("passed", 0),
                res.get("total", 0), res.get("base_seed"), elapsed)
        except OSError as e:
            print(f"[playground] progress write failed drill={d.id}: {e}", file=sys.stderr, flush=True)
            res["progress"] = None
            res["progress_error"] = str(e)
    return res


@handler
def api_save(did, body):
    d = _drill_or_404(did)
    body = _obj(body)
    level = _level(d, body)
    code = _code(body)
    try:
        saved_at = _save_work(d.id, level, code)
    except OSError as e:
        import traceback
        traceback.print_exc()
        raise ApiError(500, f"save failed: {e}")
    return {"ok": True, "saved_at": saved_at}


@handler
def api_progress(q):
    return {"drills": progress.load_drills()}


def stats_section():
    """Playground block for /api/stats. Raises CatalogError when the catalog can't load (caller guards)."""
    cat = get_catalog()
    prog = progress.load_drills()
    m = mastery(cat, prog)
    by_track = {t["id"]: {"total": 0, "passed": 0} for t in cat.tracks}
    by_topic = {}
    passed_total, attempts = 0, 0
    for d in cat.drills.values():
        e = prog.get(d.id) or {}
        ok = (e.get("passes") or 0) > 0
        passed_total += ok
        attempts += e.get("attempts") or 0
        bt = by_track.setdefault(d.track, {"total": 0, "passed": 0})
        bt["total"] += 1
        bt["passed"] += ok
        key = f"{d.track}/{d.topic}"
        tp = by_topic.setdefault(key, {"track": d.track, "topic": d.topic, "total": 0, "passed": 0})
        tp["total"] += 1
        tp["passed"] += ok
    weakest = [{"group": gid, "name": g["name"], "track": g["track"], "passed": m[gid]["passed"],
                "total": m[gid]["total"], "mastery": round(m[gid]["passed"] / m[gid]["total"], 4)}
               for gid, g in cat.groups.items() if m[gid]["total"] > 0]
    weakest.sort(key=lambda x: (x["mastery"], -x["total"]))
    return {"drills_total": len(cat.drills), "drills_passed": passed_total, "attempts": attempts,
            "by_track": by_track, "by_topic": by_topic, "weakest": weakest[:8]}
