"""Runs INSIDE a subprocess. Usage: python -m core.harness <problem_dir> <solution_file>
Prints one JSON document with per-test results.  Never import this from the app directly;
use core.runner.run_tests which handles the subprocess + timeout.
"""
import copy
import importlib.util
import io
import json
import math
import sys
import time
import traceback
from contextlib import redirect_stdout
from pathlib import Path

sys.setrecursionlimit(20000)

from core.structures import CONVERT_IN, CONVERT_OUT  # noqa: E402


def _norm(x):
    """Make values comparable: tuples->lists, sets->sorted lists."""
    if isinstance(x, tuple):
        return [_norm(v) for v in x]
    if isinstance(x, (set, frozenset)):
        return sorted((_norm(v) for v in x), key=repr)
    if isinstance(x, list):
        return [_norm(v) for v in x]
    if isinstance(x, dict):
        return {str(k): _norm(v) for k, v in x.items()}
    return x


def _sorted_deep(x):
    if isinstance(x, list):
        return sorted((_sorted_deep(v) for v in x), key=repr)
    return x


def compare(got, exp, mode="exact", tol=1e-5):
    got, exp = _norm(got), _norm(exp)
    if mode == "exact":
        return got == exp
    if mode == "unordered":          # order of outer list irrelevant
        return sorted(got, key=repr) == sorted(exp, key=repr) if isinstance(got, list) else got == exp
    if mode == "unordered_deep":     # order irrelevant at every level (e.g. group anagrams)
        return _sorted_deep(got) == _sorted_deep(exp)
    if mode == "any_of":             # expected is a list of acceptable answers
        return any(compare(got, e, "exact") for e in exp)
    if mode == "float":
        try:
            return math.isclose(float(got), float(exp), rel_tol=tol, abs_tol=tol)
        except Exception:
            return False
    if mode == "float_list":
        try:
            return len(got) == len(exp) and all(math.isclose(float(a), float(b), rel_tol=tol, abs_tol=tol) for a, b in zip(got, exp))
        except Exception:
            return False
    return got == exp


def load_solution(path):
    spec = importlib.util.spec_from_file_location("user_solution", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_function(mod, meta, test):
    arg_types = meta.get("arg_types", {})
    kwargs = {}
    raw_args = copy.deepcopy(test["input"])
    for k, v in raw_args.items():
        conv = CONVERT_IN.get(arg_types.get(k))
        kwargs[k] = conv(v) if conv else v
    fn = getattr(mod.Solution(), meta["entry"])
    result = fn(**kwargs)
    conv_out = CONVERT_OUT.get(meta.get("return_type"))
    got = conv_out(result) if conv_out else result
    # in-place problems: compare the mutated argument instead of / in addition to the return
    if "expect_arg" in test:
        name, expected_state = next(iter(test["expect_arg"].items()))
        state = kwargs[name]
        conv = CONVERT_OUT.get(arg_types.get(name))
        state = conv(state) if conv else state
        if test.get("k_prefix"):
            k = result
            return {"k": k, "prefix": _norm(state)[: k if isinstance(k, int) else 0]}, {"k": test["output"], "prefix": expected_state[: test["output"]]}
        return _norm(state), expected_state
    return got, test["output"]


def run_class(mod, meta, test):
    ops, args = test["input"]["ops"], test["input"]["args"]
    cls = getattr(mod, ops[0])
    arg_types = meta.get("arg_types", {})

    def conv(a):
        # {"__obj__": [...]} -> another instance of the same class (e.g. SparseVector.dotProduct(other))
        if isinstance(a, dict) and len(a) == 1 and next(iter(a)) in ("__obj__", "__sparse__"):
            return cls(*[conv(x) for x in next(iter(a.values()))]) if next(iter(a)) == "__obj__" else cls(next(iter(a.values())))
        if isinstance(a, dict) and len(a) == 1 and next(iter(a)) in CONVERT_IN:   # {"tree": [...]} / {"list": [...]}
            k, v = next(iter(a.items()))
            return CONVERT_IN[k](v)
        return a

    obj = cls(*[conv(a) for a in args[0]])
    out = [None]
    conv_out = CONVERT_OUT.get(meta.get("return_type"))
    for op, a in zip(ops[1:], args[1:]):
        r = getattr(obj, op)(*[conv(x) for x in a])
        if conv_out is not None and r is not None and not isinstance(r, (int, float, str, bool, list, dict)):
            r = conv_out(r)
        out.append(r)
    return _norm(out), test["output"]


def main():
    problem_dir, sol_file = Path(sys.argv[1]), sys.argv[2]
    meta = json.loads((problem_dir / "meta.json").read_text(encoding="utf-8"))
    tests = json.loads((problem_dir / "tests.json").read_text(encoding="utf-8"))
    results = []
    try:
        mod = load_solution(sol_file)
        if meta.get("wrapper"):          # harness-side adapter (e.g. build a cycle, round-trip a codec)
            exec(meta["wrapper"], mod.__dict__)
    except Exception:
        print(json.dumps({"status": "error", "error": traceback.format_exc(), "results": []}))
        return
    kind = meta.get("kind", "function")
    for i, t in enumerate(tests):
        buf = io.StringIO()
        t0 = time.perf_counter()
        rec = {"index": i, "input": t["input"], "expected": t["output"], "hidden": t.get("hidden", False)}
        try:
            with redirect_stdout(buf):
                got, exp = (run_class if kind == "class" else run_function)(mod, meta, t)
            ok = compare(got, exp, t.get("compare", meta.get("compare", "exact")))
            rec.update({"passed": bool(ok), "got": got, "expected": exp})
        except Exception:
            rec.update({"passed": False, "got": None, "error": traceback.format_exc(limit=4)})
        rec["ms"] = round((time.perf_counter() - t0) * 1000, 2)
        rec["stdout"] = buf.getvalue()[-2000:]
        results.append(rec)
    passed = sum(r["passed"] for r in results)
    print(json.dumps({"status": "ok", "passed": passed, "total": len(results), "results": results}, default=str))


if __name__ == "__main__":
    main()
