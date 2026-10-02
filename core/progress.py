"""Simple JSON progress log: data/progress.json

{
  "1": {"status": "solved", "attempts": 3, "passed_runs": 1, "first_seen": "...", "last_attempt": "...",
        "solved_at": "...", "time_spent_s": 840, "confidence": 3, "notes": "...", "history": [ {...}, ... ]}
}
status: "todo" | "attempted" | "solved" | "review"   (review = solved but you want to redo it)
confidence: 1 (had to look at solution) .. 3 (could do it again cold)
"""
import json
import os
import threading
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "data" / "progress.json"
_lock = threading.Lock()


def _now():
    return datetime.now().isoformat(timespec="seconds")


def load() -> dict:
    if not FILE.exists():
        return {}
    try:
        return json.loads(FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def save(data: dict):
    FILE.parent.mkdir(parents=True, exist_ok=True)
    FILE.write_text(json.dumps(data, indent=1, sort_keys=True), encoding="utf-8")


def _entry(data, pid):
    return data.setdefault(str(pid), {
        "status": "todo", "attempts": 0, "passed_runs": 0, "first_seen": _now(), "last_attempt": None,
        "solved_at": None, "time_spent_s": 0, "confidence": None, "notes": "", "history": [],
    })


def record_run(pid: int, passed: int, total: int, elapsed_s: int = 0):
    with _lock:
        data = load()
        e = _entry(data, pid)
        e["attempts"] += 1
        e["last_attempt"] = _now()
        e["time_spent_s"] += max(0, int(elapsed_s))
        ok = total > 0 and passed == total
        if ok:
            e["passed_runs"] += 1
            if e["status"] != "review":
                e["status"] = "solved"
            e["solved_at"] = e["solved_at"] or _now()
        elif e["status"] == "todo":
            e["status"] = "attempted"
        e["history"].append({"at": _now(), "passed": passed, "total": total, "ok": ok})
        e["history"] = e["history"][-50:]
        save(data)
        return e


def update(pid: int, **fields):
    with _lock:
        data = load()
        e = _entry(data, pid)
        for k, v in fields.items():
            if k in ("status", "notes", "confidence"):
                e[k] = v
        if fields.get("status") == "todo":
            e["solved_at"] = None
        save(data)
        return e


# ----------------------------------------------------------------------------- playground drills
# Separate file so numeric problem entries (and every reader of progress.json) are unaffected.
# File shape: {"version": 1, "drills": {drill_id: entry}}; only _read_file/_write_file see the wrapper.
DRILL_FILE = ROOT / "data" / "drill_progress.json"
DRILL_LEVELS = ("skeleton", "template", "variation")
_drill_warned = False
_REPLACE_TRIES = 20
_REPLACE_DELAY_S = 0.05


def _warn_once(reason):
    global _drill_warned
    if not _drill_warned:
        _drill_warned = True
        import sys
        print(f"[playground] drill_progress.json unreadable ({reason}); treating as empty", file=sys.stderr, flush=True)


def _read_file() -> dict:
    from core.paths import lp
    f = lp(DRILL_FILE)
    try:
        if not f.exists():
            return {"version": 1, "drills": {}}
        d = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:      # JSONDecodeError / UnicodeDecodeError are ValueErrors
        _warn_once(f"{type(e).__name__}: {e}")
        return {"version": 1, "drills": {}}
    if type(d) is not dict or type(d.get("drills")) is not dict:
        _warn_once("wrong shape")
        return {"version": 1, "drills": {}}
    d["drills"] = {k: v for k, v in d["drills"].items() if type(v) is dict}
    return d


def _write_file(drills: dict):
    from core.paths import lp
    f = lp(DRILL_FILE)
    f.parent.mkdir(parents=True, exist_ok=True)
    tmp = f.with_name(f.name + ".tmp")
    tmp.write_text(json.dumps({"version": 1, "drills": drills}, indent=1, sort_keys=True), encoding="utf-8")
    # On Windows, os.replace raises PermissionError while another process (AV scanner, indexer) briefly holds
    # the destination open. Retry for up to ~1 s before giving up; callers handle the final OSError.
    for attempt in range(_REPLACE_TRIES):
        try:
            os.replace(str(tmp), str(f))
            return
        except PermissionError:
            if attempt == _REPLACE_TRIES - 1:
                raise
            time.sleep(_REPLACE_DELAY_S)


def load_drills() -> dict:
    """The drills map {drill_id: entry}; {} if missing/corrupt/wrong shape. Never raises."""
    return _read_file()["drills"]


def _drill_entry(drills, did):
    e = drills.get(did)
    if type(e) is not dict:
        e = drills[did] = {}
    e.setdefault("status", "todo")
    e.setdefault("attempts", 0)
    e.setdefault("passes", 0)
    lv = e.get("levels_passed")
    if type(lv) is not dict:
        lv = e["levels_passed"] = {}
    for L in DRILL_LEVELS:
        lv.setdefault(L, None)
    e.setdefault("first_seen", _now())
    e.setdefault("last_attempt", None)
    e.setdefault("first_pass_at", None)
    e.setdefault("time_spent_s", 0)
    e.setdefault("reference_revealed", False)
    e.setdefault("revealed_levels", [])
    e.setdefault("reference_revealed_at", None)
    if type(e.get("history")) is not list:
        e["history"] = []
    return e


def record_drill_submit(drill_id, level, ok, status, passed, total, base_seed, elapsed_s=0) -> dict:
    with _lock:
        drills = _read_file()["drills"]
        e = _drill_entry(drills, drill_id)
        now = _now()
        e["attempts"] += 1
        e["last_attempt"] = now
        e["time_spent_s"] += max(0, int(elapsed_s or 0))
        if ok:
            e["passes"] += 1
            e["levels_passed"][level] = e["levels_passed"].get(level) or now
            e["status"] = "passed"
            e["first_pass_at"] = e["first_pass_at"] or now
        elif e["status"] == "todo":
            e["status"] = "attempted"
        e["history"].append({"at": now, "level": level, "ok": bool(ok), "status": status,
                             "passed": passed, "total": total, "seed": base_seed})
        e["history"] = e["history"][-50:]
        _write_file(drills)
        return e


def mark_reference_revealed(drill_id, level) -> dict:
    with _lock:
        drills = _read_file()["drills"]
        e = _drill_entry(drills, drill_id)
        e["reference_revealed"] = True
        if level not in e["revealed_levels"]:
            e["revealed_levels"].append(level)
        e["reference_revealed_at"] = e["reference_revealed_at"] or _now()
        _write_file(drills)
        return e
