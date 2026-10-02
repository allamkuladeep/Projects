"""Run a solution against a problem's tests in an isolated subprocess with a timeout."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from core.paths import lp

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / "problems"


def run_subprocess(args: list, timeout: float) -> subprocess.CompletedProcess:
    """[sys.executable, *args] in ROOT. Raises subprocess.TimeoutExpired; never UnicodeDecodeError."""
    env = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8", "PYTHONHASHSEED": "0"}
    return subprocess.run([sys.executable, *args], cwd=str(ROOT), capture_output=True,
                          stdin=subprocess.DEVNULL,
                          text=True, encoding="utf-8", errors="replace", timeout=timeout, env=env)


def problem_dir(pid: int) -> Path:
    matches = sorted(lp(PROBLEMS).glob(f"{int(pid):04d}_*"))
    if not matches:
        raise FileNotFoundError(f"No problem folder for id {pid}")
    return lp(matches[0])


def run_tests(pid: int, code: str, timeout: float = 10.0) -> dict:
    pdir = problem_dir(pid)
    if not (pdir / "tests.json").exists():
        return {"status": "no_tests", "error": "This problem has no tests yet - add tests.json (see README)."}
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(code)
        tmp = f.name
    try:
        proc = run_subprocess(["-m", "core.harness", str(pdir), tmp], timeout)
    except subprocess.TimeoutExpired:
        return {"status": "timeout", "error": f"Time limit exceeded ({timeout:.0f}s for the whole test set). Infinite loop or too slow?"}
    finally:
        try:
            Path(tmp).unlink()
        except OSError:
            pass
    if proc.returncode != 0 and not proc.stdout.strip():
        return {"status": "error", "error": proc.stderr[-4000:]}
    try:
        return json.loads(proc.stdout.strip().splitlines()[-1])
    except Exception:
        return {"status": "error", "error": (proc.stdout + "\n" + proc.stderr)[-4000:]}
