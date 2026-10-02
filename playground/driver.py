"""Runs INSIDE a subprocess:  python -m playground.driver <job.json>      (design §5.2-§5.6)

Never import this from the server for execution; use playground.runner.run_drill, which owns the
subprocess, timeout and temp dir.  `compare_case` and `to_json_value` are importable for unit tests.

Job file keys: drill_dir, contract ("main"|"variation"), mode ("run"|"submit"|"gencheck"), user_file,
cases (list of inputs or null), base_seed, count, user_rng_salt, progress_file, result_file.
The result is written to result_file (never stdout) so user prints cannot corrupt the protocol.
"""
import io
import importlib.util
import json
import os
import random
import re
import reprlib
import sys
import threading
import time
import traceback
from contextlib import redirect_stdout
from pathlib import Path

from core.harness import _norm, compare as harness_compare
from core.paths import clean_text, lp
from core.structures import CONVERT_IN, ListNode, TreeNode, graph_to_adj, to_list_safe, to_tree_list_safe
from playground import seeding
from playground.schema import input_shape_error

# Private, cycle-safe output table (used for EVERY output conversion; core CONVERT_OUT is never used here).
OUT = {"list": to_list_safe, "tree": to_tree_list_safe, "graph": graph_to_adj}

MARKERS = ("__unserializable__", "__invalid_structure__")
TRUNC_BYTES = 256 * 1024
CLASS_OP_CAP = 2000
GEN_SEEDS = [0, 1, 2, 12345, 2**62 + 7]
_OP_RX = re.compile(r"^op (\d+):")


class RefOutputError(Exception):
    """Reference produced an unconvertible value."""


class CheckerError(Exception):
    """Checker raised or returned a value that is not True/False/str."""


class Internal(Exception):
    def __init__(self, stage, message):
        super().__init__(message)
        self.stage = stage
        self.message = message


# ----------------------------------------------------------------------------- contract helpers
def normalize_contract(c: dict) -> dict:
    kind = c["kind"]
    out = {
        "kind": kind, "entry": c["entry"], "compare": c["compare"],
        "float_tol": c.get("float_tol", 1e-6), "rng_param": c.get("rng_param"),
        "samples": c.get("samples", []), "min_size": c.get("min_size", 0), "max_size": c["max_size"],
        "timeout_s": c.get("timeout_s", 10),
    }
    if kind == "function":
        out.update(params=list(c.get("params", [])), arg_types=dict(c.get("arg_types") or {}),
                   return_type=c.get("return_type"), output_from=c.get("output_from", "return"), methods=None)
    else:
        out.update(methods=list(c.get("methods", [])), params=None, arg_types={}, return_type=None,
                   output_from="return")
    return out


def load_contract(drill_dir, contract: str):
    drill_dir = lp(drill_dir)
    spec = json.loads((drill_dir / "spec.json").read_text(encoding="utf-8"))
    if contract == "variation":
        return spec, normalize_contract(spec["variation"]), drill_dir / "variation"
    return spec, normalize_contract(spec), drill_dir


def load_module(name: str, path):
    path = lp(path)
    sp = importlib.util.spec_from_file_location(name, str(path))
    if sp is None or sp.loader is None:
        raise ImportError(f"cannot load {name} from {path.name}")
    mod = importlib.util.module_from_spec(sp)
    sys.modules[name] = mod
    sp.loader.exec_module(mod)
    return mod


# ----------------------------------------------------------------------------- output conversion
def _safe_repr(x):
    try:
        return reprlib.repr(x)
    except Exception:
        try:
            return f"<unrepresentable {type(x).__name__}>"
        except Exception:
            return "<unrepresentable>"


def to_json_value(x, who: str, typ=None):
    """Convert an output to a plain JSON value. who: "user" | "reference"."""
    try:
        if typ is not None:
            x2 = OUT[typ](x)
        elif isinstance(x, ListNode):
            x2 = OUT["list"](x)
        elif isinstance(x, TreeNode):
            x2 = OUT["tree"](x)
        else:
            x2 = x
        return json.loads(json.dumps(_norm(x2), allow_nan=False))
    except Exception as e:
        if who == "reference":
            raise RefOutputError(f"reference output not JSON-serializable: {type(e).__name__}: {_safe_repr(x)[:300]}")
        return {"__unserializable__": f"{type(e).__name__}: " + _safe_repr(x)[:500]}


def _is_marker(v):
    return type(v) is dict and len(v) == 1 and next(iter(v)) in MARKERS


def _has_marker(v):
    if _is_marker(v):
        return True
    return type(v) is list and any(_is_marker(x) for x in v)


def _conv_arg(a):
    if type(a) is dict and len(a) == 1 and next(iter(a)) in CONVERT_IN:
        k, v = next(iter(a.items()))
        return CONVERT_IN[k](v)
    return a


# ----------------------------------------------------------------------------- execution (§5.4)
def _node_ids(head):
    ids, seen, i = {}, set(), 0
    while head is not None and id(head) not in seen:
        seen.add(id(head))
        ids[id(head)] = i
        i += 1
        head = getattr(head, "next", None)
    return ids


def execute(module, c: dict, inp, who: str, rng_seed: int, state: dict):
    """Run one case. Class drills fill state["out"] / state["op"] so a failure can report partial output."""
    if c["kind"] == "function":
        kwargs = {}
        for p in c["params"]:
            t = c["arg_types"].get(p)
            kwargs[p] = CONVERT_IN[t](inp[p]) if t else inp[p]
        rt = c["return_type"]
        idmap = None
        if rt == "node_index":
            lp_name = next(p for p, t in c["arg_types"].items() if t in ("list", "cycle_list"))
            idmap = _node_ids(kwargs[lp_name])
        if c["rng_param"]:
            kwargs[c["rng_param"]] = random.Random(rng_seed)
        r = getattr(module, c["entry"])(**kwargs)
        of = c["output_from"]
        if rt == "node_index":
            ret = -1 if r is None else idmap.get(id(r), "<foreign node>")
        else:
            ret = None
        if of == "return":
            return ret if rt == "node_index" else to_json_value(r, who, rt)
        p = of.split(":", 1)[1]
        arg_state = to_json_value(kwargs[p], who, c["arg_types"].get(p))
        if of.startswith("arg:"):
            return arg_state
        return [ret if rt == "node_index" else to_json_value(r, who, rt), arg_state]

    ops, args = inp["ops"], inp["args"]
    cls = getattr(module, c["entry"])
    state["op"], state["out"] = 0, []
    kw = {c["rng_param"]: random.Random(rng_seed)} if c["rng_param"] else {}
    obj = cls(*[_conv_arg(a) for a in args[0]], **kw)
    state["out"] = [None]
    for k in range(1, len(ops)):
        state["op"] = k
        r = getattr(obj, ops[k])(*[_conv_arg(a) for a in args[k]])
        state["out"].append(to_json_value(r, who))
    return state["out"]


# ----------------------------------------------------------------------------- comparison (§5.5)
def _call_checker(checker, inp, got, expected):
    try:
        r = checker.check(json.loads(json.dumps(inp)), got, expected)
    except Exception as e:
        raise CheckerError(f"checker raised {type(e).__name__}: {e}")
    if r is True or r is False or type(r) is str:
        return r
    raise CheckerError(f"checker returned {type(r).__name__}, expected True/False/str")


def compare_case(spec, inp, got, expected, checker=None):
    """-> (ok, op_index, reason). `spec` is a (normalized or raw) contract dict."""
    mode = spec["compare"]
    tol = spec.get("float_tol", 1e-6)
    kind = spec["kind"]
    if mode == "custom":
        r = _call_checker(checker, inp, got, expected)
        if r is True:
            return True, None, None
        reason = r if type(r) is str else None
        op_index = None
        if kind == "class" and reason:
            m = _OP_RX.match(reason)
            if m:
                op_index = int(m.group(1))
        return False, op_index, reason
    if kind == "class":
        if type(got) is not list or type(expected) is not list:
            return False, 0, "per-op output must be a list"
        if len(got) != len(expected):
            return False, min(len(got), len(expected)), f"{len(got)} op outputs, expected {len(expected)}"
        for k, (g, e) in enumerate(zip(got, expected)):
            if not harness_compare(g, e, mode, tol=tol):
                return False, k, None
        return True, None, None
    return bool(harness_compare(got, expected, mode, tol=tol)), None, None


# ----------------------------------------------------------------------------- helpers
class _Ctx:
    def __init__(self, job):
        self.job = job
        self.progress_fh = open(lp(job["progress_file"]), "a", encoding="utf-8")
        tmp = os.path.dirname(os.fspath(job["user_file"])) if job.get("user_file") else None
        self.tmp_prefixes = []
        if tmp:
            plain = tmp[4:] if tmp.startswith("\\\\?\\") else tmp
            self.tmp_prefixes = [tmp + os.sep, plain + os.sep]

    def progress(self, obj):
        self.progress_fh.write(json.dumps(obj) + "\n")
        self.progress_fh.flush()

    def clean(self, text):
        for p in self.tmp_prefixes:
            text = text.replace(p, "")
        return clean_text(text)


def _user_tb(ctx, exc, user_file):
    """Traceback starting at the first user frame (driver frames hidden), limit 6, last 4000 chars."""
    tb = exc.__traceback__
    uf = os.path.normcase(os.fspath(user_file))
    t = tb
    while t is not None and os.path.normcase(t.tb_frame.f_code.co_filename) != uf:
        t = t.tb_next
    text = "".join(traceback.format_exception(type(exc), exc, t, limit=6))
    return ctx.clean(text)[-4000:]


def _full_tb(ctx, exc):
    return ctx.clean("".join(traceback.format_exception(type(exc), exc, exc.__traceback__, limit=8)))[-4000:]


def _summary(case):
    return {"index": case["index"], "kind": case["kind"], "seed": case["seed"], "size": case["size"]}


def _truncate(v):
    s = json.dumps(v)
    n = len(s.encode("utf-8"))
    if n > TRUNC_BYTES:
        return {"__truncated__": True, "bytes": n, "preview": s[:4000]}, True
    return v, False


def _base_result(job):
    sub = job["mode"] == "submit"
    return {"status": None, "mode": job["mode"], "level": None,
            "base_seed": seeding.seed_out(job["base_seed"]) if sub else None,
            "count": job["count"] if sub else None, "passed": 0, "total": 0, "executed": 0,
            "first_failure": None, "runtime_ms": 0.0, "wall_ms": None, "error": None, "internal_stage": None,
            "timeout_case": None, "cases": [], "sample_mismatch": []}


def _rng_seed(case, who, salt):
    if who == "user" and salt is not None:
        return seeding.derive_seed(salt, f"user-rng-case{case['index']}")
    if case["kind"] == "random":
        return seeding.derive_seed(case["seed"], "rng")
    return seeding.derive_seed(0, f"rng-case{case['index']}")


# ----------------------------------------------------------------------------- gencheck (validate only)
def gencheck(job):
    spec, c, cdir = load_contract(job["drill_dir"], job["contract"])
    errors = []
    try:
        gen = load_module("pg_gen", cdir / "gen.py")
    except Exception as e:
        return {"status": "fail", "errors": [{"code": "GEN_JSON", "reason": f"gen.py import failed: {type(e).__name__}: {e}"}]}
    lo, hi = c["min_size"], c["max_size"]
    sizes = sorted({lo, (lo + hi) // 2, hi})
    seen_codes = set()

    def add(code, reason):
        if code not in seen_codes:
            seen_codes.add(code)
            errors.append({"code": code, "reason": reason})

    for seed in GEN_SEEDS:
        for size in sizes:
            dumps = []
            for _ in range(2):
                try:
                    v = gen.gen(random.Random(seed), size)
                except Exception as e:
                    add("GEN_JSON", f"gen raised {type(e).__name__}: {e} (seed {seed}, size {size})")
                    dumps = None
                    break
                try:
                    dumps.append(json.dumps(v, sort_keys=True, allow_nan=False))
                except Exception as e:
                    add("GEN_JSON", f"gen output not JSON-serializable: {type(e).__name__}: {e} (seed {seed}, size {size})")
                    dumps = None
                    break
                shape = input_shape_error(c, json.loads(dumps[-1]))
                if shape:
                    add("GEN_JSON", f"{shape} (seed {seed}, size {size})")
                elif c["kind"] == "class" and len(v["ops"]) > CLASS_OP_CAP:
                    add("GEN_JSON", f"{len(v['ops'])} ops > cap {CLASS_OP_CAP} (seed {seed}, size {size})")
            if dumps and len(dumps) == 2 and dumps[0] != dumps[1]:
                add("GEN_NONDET", f"two calls with seed {seed}, size {size} differ (use only rng)")
    return {"status": "fail" if errors else "ok", "errors": errors}


# ----------------------------------------------------------------------------- run / submit
def run_job(job, ctx):
    res = _base_result(job)
    mode = job["mode"]
    salt = job.get("user_rng_salt")

    def internal(stage, msg):
        res.update(status="internal_error", internal_stage=stage, error=ctx.clean(msg)[-4000:], cases=[])
        return res

    try:
        spec, c, cdir = load_contract(job["drill_dir"], job["contract"])
    except Exception as e:
        return internal("driver", f"cannot load contract: {_full_tb(ctx, e)}")

    # ---- reference phase
    ctx.progress({"phase": "reference"})
    try:
        ref = load_module("pg_reference", cdir / "reference.py")
        gen = load_module("pg_gen", cdir / "gen.py") if mode == "submit" else None
        checker = load_module("pg_checker", cdir / "checker.py") if c["compare"] == "custom" else None
    except Exception as e:
        return internal("reference_import", _full_tb(ctx, e))

    # ---- build cases
    samples = c["samples"]
    sample_inputs = [json.dumps(s["input"], sort_keys=True) for s in samples]
    cases = []
    if mode == "run":
        raw = job.get("cases")
        if raw is None:
            for j, s in enumerate(samples):
                cases.append({"index": j, "kind": "sample", "seed": None, "size": None, "input": s["input"],
                              "sample": j})
        else:
            for j, inp in enumerate(raw):
                key = json.dumps(inp, sort_keys=True)
                sj = sample_inputs.index(key) if key in sample_inputs else None
                cases.append({"index": j, "kind": "sample" if sj is not None else "custom", "seed": None,
                              "size": None, "input": inp, "sample": sj})
    else:
        for j, s in enumerate(samples):
            cases.append({"index": j, "kind": "sample", "seed": None, "size": None, "input": s["input"], "sample": j})
        count, base = job["count"], job["base_seed"]
        for i in range(count):
            seed_i = seeding.derive_seed(base, i)
            size_i = seeding.size_for(i, count, c["min_size"], c["max_size"])
            try:
                inp = gen.gen(random.Random(seed_i), size_i)
                inp = json.loads(json.dumps(inp, allow_nan=False))
            except Exception as e:
                return internal("gen", f"gen failed (seed {seed_i}, size {size_i}): {_full_tb(ctx, e)}")
            shape = input_shape_error(c, inp)
            if shape:
                return internal("gen", f"gen output has the wrong shape (seed {seed_i}, size {size_i}): {shape}")
            cases.append({"index": len(samples) + i, "kind": "random", "seed": seed_i, "size": size_i,
                          "input": inp, "sample": None})
    res["total"] = len(cases)

    # ---- expected outputs (frozen before user code is imported)
    for case in cases:
        case["json"] = json.dumps(case["input"])
        ctx.progress({"phase": "reference", "case": case["index"], "kind": case["kind"], "seed": case["seed"]})
        state = {}
        try:
            exp = execute(ref, c, json.loads(case["json"]), "reference", _rng_seed(case, "reference", None), state)
        except RefOutputError as e:
            return internal("reference", f"case {case['index']}: {e}")
        except Exception as e:
            if case["kind"] == "custom":
                case["invalid"] = f"Reference rejected this testcase: {type(e).__name__}: {e}"[:2000]
                continue
            return internal("reference", f"reference failed on case {case['index']} ({case['kind']}, seed {case['seed']}): {_full_tb(ctx, e)}")
        if _has_marker(exp):
            return internal("reference", f"reference output on case {case['index']} is invalid: {json.dumps(exp)[:300]}")
        case["expected"] = exp
        if case["sample"] is not None:
            want = samples[case["sample"]]["output"]
            try:
                if c["compare"] == "custom":
                    ok = _call_checker(checker, case["input"], want, exp) is True
                else:
                    ok = compare_case(c, case["input"], want, exp)[0]
            except CheckerError as e:
                return internal("checker", f"sample {case['sample'] + 1}: {e}")
            if not ok:
                res["sample_mismatch"].append(case["sample"])

    # ---- user import
    ctx.progress({"phase": "user_import"})
    user_file = job["user_file"]
    buf = io.StringIO()
    try:
        with redirect_stdout(buf):
            user = load_module("user_solution", user_file)
        fn = getattr(user, c["entry"], None)
        if fn is None:
            raise AttributeError(f"your code must define {'class' if c['kind'] == 'class' else 'function'} "
                                 f"'{c['entry']}' at module level")
        if not callable(fn):
            raise TypeError(f"'{c['entry']}' is not callable")
    except KeyboardInterrupt:
        raise
    except BaseException as e:
        res.update(status="compile_error", error=_user_tb(ctx, e, user_file))
        return res

    # ---- user cases
    executed, passed, total_ms = 0, 0, 0.0
    first_failure = None
    out_cases = []
    for case in cases:
        rec = {"index": case["index"], "kind": case["kind"], "seed": case["seed"], "size": case["size"]}
        if "invalid" in case:
            rec.update(passed=False, status="invalid_testcase", input=case["input"], expected=None, got=None,
                       op_index=None, reason=case["invalid"], stdout="", error=case["invalid"], ms=0.0)
            executed += 1
            out_cases.append(rec)
            if first_failure is None:
                first_failure = case["index"]
            continue
        ctx.progress({"phase": "user", "case": case["index"], "kind": case["kind"], "seed": case["seed"]})
        buf = io.StringIO()
        state = {}
        status, got, op_index, reason, err = "passed", None, None, None, None
        t0 = time.perf_counter()
        try:
            with redirect_stdout(buf):
                got = execute(user, c, json.loads(case["json"]), "user", _rng_seed(case, "user", salt), state)
        except KeyboardInterrupt:
            raise
        except BaseException as e:
            status, err = "runtime_error", _user_tb(ctx, e, user_file)
            if c["kind"] == "class":
                got, op_index = state.get("out", []), state.get("op", 0)
        ms = (time.perf_counter() - t0) * 1000
        total_ms += ms
        executed += 1
        if status == "passed":
            try:
                ok, op_index, reason = compare_case(c, case["input"], got, case["expected"], checker)
            except CheckerError as e:
                return internal("checker", f"case {case['index']}: {e}")
            if not ok:
                status = "wrong_answer"
                if reason is None and _is_marker(got):
                    reason = next(iter(got.values()))
        ok = status == "passed"
        passed += ok
        rec["passed"] = ok
        rec["ms"] = round(ms, 3)
        full = not (ok and mode == "submit" and case["kind"] == "random")
        if full:
            rec.update(status=status, input=case["input"], expected=case["expected"], got=got, op_index=op_index,
                       reason=reason, stdout=buf.getvalue()[-2000:], error=err)
        out_cases.append(rec)
        if not ok and first_failure is None:
            first_failure = case["index"]
        if not ok and mode == "submit":
            break

    res.update(passed=passed, executed=executed, first_failure=first_failure, runtime_ms=round(total_ms, 3),
               cases=out_cases)
    if first_failure is None and executed == len(cases):
        res["status"] = "accepted"
    else:
        res["status"] = next(r["status"] for r in out_cases if not r["passed"])
    return res


def finalize(res):
    """Truncate large values and add input_bytes/input_truncated (applied after comparison)."""
    for rec in res.get("cases", []):
        if "input" not in rec:
            continue
        rec["input_bytes"] = len(json.dumps(rec["input"]).encode("utf-8"))
        rec["input"], rec["input_truncated"] = _truncate(rec["input"])
        rec["expected"], _ = _truncate(rec["expected"])
        rec["got"], _ = _truncate(rec["got"])
    return res


def _work(job, holder):
    ctx = None
    try:
        ctx = _Ctx(job)
        if job["mode"] == "gencheck":
            holder["result"] = gencheck(job)
        else:
            holder["result"] = finalize(run_job(job, ctx))
    except BaseException as e:      # a driver bug must still produce a result
        msg = "".join(traceback.format_exception(type(e), e, e.__traceback__))[-4000:]
        if job.get("mode") == "gencheck":
            holder["result"] = {"status": "fail", "errors": [{"code": "GEN_JSON", "reason": f"driver error: {msg}"}]}
        else:
            r = _base_result(job)
            r.update(status="internal_error", internal_stage="driver", error=clean_text(msg))
            holder["result"] = r
    finally:
        if ctx is not None:
            try:
                ctx.progress_fh.close()
            except Exception:
                pass


def main(argv=None):
    sys.dont_write_bytecode = True
    sys.setrecursionlimit(20000)
    for size in (128 * 1024 * 1024, 64 * 1024 * 1024):
        try:
            threading.stack_size(size)
            break
        except (ValueError, RuntimeError):
            continue
    argv = sys.argv[1:] if argv is None else argv
    job = json.loads(lp(argv[0]).read_text(encoding="utf-8"))
    holder = {}
    t = threading.Thread(target=_work, args=(job, holder), name="pg-worker")
    t.start()
    t.join()
    result = holder.get("result")
    if result is None:
        r = _base_result(job)
        r.update(status="internal_error", internal_stage="driver", error="driver worker produced no result")
        result = r
    tmp = lp(job["result_file"] + ".tmp")
    tmp.write_text(json.dumps(result, default=str), encoding="utf-8")
    os.replace(str(tmp), str(lp(job["result_file"])))
    try:
        sys.stdout.flush()
        sys.stderr.flush()
    except Exception:
        pass
    os._exit(0)    # don't wait for stray non-daemon threads started by user code


if __name__ == "__main__":
    main()
