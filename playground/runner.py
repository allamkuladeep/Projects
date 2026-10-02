"""Server side of drill execution (design §5.1, §5.7): job file -> driver subprocess -> parsed result."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time

from core.paths import lp
from core.runner import run_subprocess
from playground import seeding

_RUN_SLOTS = threading.BoundedSemaphore(4)


class Busy(Exception):
    """No run slot became free within 30 s."""


def _read_progress(path):
    lines = []
    try:
        with open(lp(path), encoding="utf-8", errors="replace") as fh:
            for ln in fh:
                ln = ln.strip()
                if not ln:
                    continue
                try:
                    lines.append(json.loads(ln))
                except ValueError:
                    pass       # a torn last line after a kill
    except OSError:
        pass
    return lines


def _synth(mode, level, base_seed, count, total, executed, **kw):
    sub = mode == "submit"
    r = {"status": None, "mode": mode, "level": level,
         "base_seed": seeding.seed_out(base_seed) if sub else None, "count": count if sub else None,
         "passed": 0, "total": total, "executed": executed, "first_failure": None, "runtime_ms": 0.0,
         "wall_ms": None, "error": None, "internal_stage": None, "timeout_case": None, "cases": [],
         "sample_mismatch": []}
    r.update(kw)
    return r


def _case_summary(line):
    return {"index": line.get("case"), "kind": line.get("kind"), "seed": line.get("seed"), "size": None}


def _log_internal(drill, level, res):
    first = (res.get("error") or "").strip().splitlines()
    first = first[0] if first else ""
    print(f"[playground] internal_error drill={drill.id} level={level} stage={res.get('internal_stage')}: {first}",
          file=sys.stderr, flush=True)


def run_drill(drill, contract: str, level: str, code: str, mode: str, *, cases=None, base_seed=None,
              count=None, timeout=None, limiter=_RUN_SLOTS, user_rng_salt=None) -> dict:
    """Execute a drill contract in a driver subprocess. See design §5.1 for the arguments."""
    c = drill.spec["variation"] if contract == "variation" else drill.spec
    if timeout is None:
        timeout = c.get("timeout_s", 10)
    if mode == "submit":
        count = seeding.DEFAULT_COUNT if count is None else count
        base_seed = seeding.new_base_seed() if base_seed is None else base_seed
    else:
        count = None if mode == "run" else count
    n_samples = len(c.get("samples", []))
    planned = (n_samples + count) if mode == "submit" else (len(cases) if cases is not None else n_samples)

    acquired = False
    if limiter is not None:
        if not limiter.acquire(timeout=30):
            raise Busy("Too many runs in progress, try again")
        acquired = True
    tmp = None
    try:
        tmp = tempfile.mkdtemp(prefix="pg_")
        tdir = lp(tmp)
        user_file = tdir / "user.py"
        if mode != "gencheck":
            user_file.write_text(code if code is not None else "", encoding="utf-8")
        job = {"drill_dir": str(lp(drill.dir)), "contract": contract, "mode": mode, "user_file": str(user_file),
               "cases": cases, "base_seed": base_seed, "count": count, "user_rng_salt": user_rng_salt,
               "progress_file": str(tdir / "progress.jsonl"), "result_file": str(tdir / "result.json")}
        job_path = tdir / "job.json"
        job_path.write_text(json.dumps(job), encoding="utf-8")

        t0 = time.perf_counter()
        proc, timed_out = None, False
        try:
            proc = run_subprocess(["-m", "playground.driver", str(job_path)], timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
        wall_ms = int(round((time.perf_counter() - t0) * 1000))

        result = None
        rf = tdir / "result.json"
        if not timed_out:
            try:
                result = json.loads(rf.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                result = None

        if mode == "gencheck":
            if timed_out:
                return {"status": "fail", "errors": [{"code": "GEN_NONDET", "reason": f"gen did not finish within {timeout}s"}]}
            if result is None:
                rc = proc.returncode if proc is not None else "?"
                return {"status": "fail", "errors": [{"code": "GEN_NONDET", "reason": f"gen process exited abruptly (code {rc})"}]}
            return result

        lines = _read_progress(tdir / "progress.jsonl")
        last = lines[-1] if lines else {}
        phase = last.get("phase")
        n_user = sum(1 for ln in lines if ln.get("phase") == "user")
        common = dict(mode=mode, level=level, base_seed=base_seed, count=count, total=planned, executed=n_user)

        if result is None and timed_out:
            if phase == "user":
                result = _synth(status="timeout", timeout_case=_case_summary(last),
                                error=f"Time Limit Exceeded ({timeout:g}s for the whole run)", **common)
            elif phase == "user_import":
                result = _synth(status="timeout",
                                error=f"Time Limit Exceeded ({timeout:g}s) while importing your code "
                                      f"- does top-level code loop?", **common)
            elif phase == "reference" and last.get("kind") == "custom":
                j = last.get("case", 0)
                result = _synth(status="invalid_testcase", timeout_case=_case_summary(last),
                                error=f"Reference did not finish on case {j + 1} - input outside the drill's constraints?",
                                **common)
            else:
                result = _synth(status="internal_error", internal_stage="reference",
                                error=f"reference did not finish within {timeout:g}s"
                                      + (f" (case {last.get('case')}, seed {last.get('seed')})" if "case" in last else ""),
                                **common)
        elif result is None:
            rc = proc.returncode if proc is not None else "?"
            tail = (proc.stderr or "")[-2000:] if proc is not None else ""
            if phase in ("user", "user_import"):
                where = f" during case {last.get('case', 0) + 1}" if phase == "user" else " while importing your code"
                result = _synth(status="runtime_error",
                                error=f"Python process exited abruptly (code {rc}){where}\n{tail}".rstrip(), **common)
            else:
                result = _synth(status="internal_error", internal_stage="driver",
                                error=f"driver exited without a result (code {rc})\n{tail}".rstrip(), **common)

        result["level"] = level
        result["wall_ms"] = wall_ms
        if result.get("status") == "internal_error":
            _log_internal(drill, level, result)
        return result
    finally:
        if tmp is not None:
            shutil.rmtree(lp(tmp), ignore_errors=True)
            if os.path.exists(lp(tmp)):
                time.sleep(0.2)
                shutil.rmtree(lp(tmp), ignore_errors=True)
        if acquired:
            limiter.release()
