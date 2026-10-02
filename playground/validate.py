"""Fail-closed content validation (design §9).

    py -3 -m playground.validate [--jobs N] [--only GLOB] [--seed S] [--count C] [--root DIR] [--groups FILE]

Prints `FAIL <drill_id or group> <CODE>: <reason>` lines, a summary, and a final line `<N> failures`.
Exit code 0 (clean), 1 (failures), 2 (validate itself crashed).
"""
import argparse
import copy
import fnmatch
import hashlib
import importlib.util
import json
import os
import re
import sys
import time
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True

from core.paths import lp, strip_lp  # noqa: E402
from playground import catalog  # noqa: E402
from playground.runner import run_drill  # noqa: E402
from playground.schema import validate_spec  # noqa: E402

ROOT = catalog.ROOT
NEW_IDS = {"MAJORITY", "COORDCOMP", "RANGEPREFIX", "ORDEREDSET", "SHORTPATH",
           "SCC", "DPTREE", "DPDIGIT", "MITM", "NUMTHEORY"}
ORIG_SHA256 = "7fcee77dd1ac56cf7f90b72a81b6ba0a2bf52a585d849054666b29cc33ad0c09"
HEADINGS = ["Goal", "Contract", "Edge cases", "Examples", "Constraints", "Target complexity"]
PLACEHOLDER_RX = re.compile(r"\b(TODO|TBD|FIXME)\b")
TODO_RX = re.compile(r"\bTODO\b")
PROBES = [None, 0, "", [], {}, [None], [[]], [{}], {"__unserializable__": "x"}, {"__invalid_structure__": "x"}]
MAIN_FILES = ["drill.md", "starter.py", "skeleton.py", "reference.py", "gen.py"]
VAR_FILES = ["drill.md", "starter.py", "reference.py", "gen.py"]


class Report:
    def __init__(self):
        self.fails = []
        self._seen = set()

    def fail(self, name, code, reason):
        key = (name, code, reason)
        if key not in self._seen:
            self._seen.add(key)
            self.fails.append((name, code, reason))


def _read(p):
    try:
        return lp(p).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def _discover(root):
    root = lp(root)
    out = []
    if not root.is_dir():
        return out
    for t in sorted(os.scandir(root), key=lambda e: e.name):
        if not t.is_dir():
            continue
        for g in sorted(os.scandir(t.path), key=lambda e: e.name):
            if not g.is_dir():
                continue
            for d in sorted(os.scandir(g.path), key=lambda e: e.name):
                if d.is_dir() and os.path.isfile(os.path.join(d.path, "spec.json")):
                    out.append(Path(d.path))
    return out


def _short(v, n=300):
    s = v if isinstance(v, str) else json.dumps(v, default=str)
    s = " ".join(s.split())
    return s[:n]


# ----------------------------------------------------------------------------- phase 1: static
def _check_md(rep, name, path, where):
    txt = _read(path)
    if txt is None or not txt.strip():
        rep.fail(name, "DRILL_MD", f"{where}drill.md missing or empty")
        return
    missing = [h for h in HEADINGS if not re.search(r"^## " + re.escape(h) + r"\s*$", txt, re.M)]
    if missing:
        rep.fail(name, "DRILL_MD", f"{where}drill.md missing heading(s): {', '.join('## ' + h for h in missing)}")


def _check_placeholders(rep, name, cdir, where, files):
    for f in files:
        txt = _read(cdir / f)
        if txt is None:
            continue
        m = PLACEHOLDER_RX.search(txt)
        if m:
            line = txt[:m.start()].count("\n") + 1
            rep.fail(name, "PLACEHOLDER", f"{where}{f}:{line} contains '{m.group(1)}'")


def _compile(rep, name, path, code, where):
    src = _read(path)
    if src is None:
        return False
    try:
        compile(src, path.name, "exec")
        return True
    except SyntaxError as e:
        rep.fail(name, code, f"{where}{path.name}:{e.lineno}: {e.msg}")
        return False


def _probe_checker(rep, name, cdir, contract, where, idx):
    try:
        sp = importlib.util.spec_from_file_location(f"pg_probe_checker_{idx}", str(lp(cdir / "checker.py")))
        mod = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(mod)
    except Exception as e:
        rep.fail(name, "CHECKER_FRAGILE", f"{where}checker.py import failed: {type(e).__name__}: {e}")
        return
    for si, s in enumerate(contract.get("samples") or [], 1):
        for g in PROBES:
            try:
                r = mod.check(copy.deepcopy(s["input"]), copy.deepcopy(g), copy.deepcopy(s["output"]))
            except Exception as e:
                rep.fail(name, "CHECKER_FRAGILE",
                         f"{where}check() raised {type(e).__name__}: {e} for got={json.dumps(g)} (sample {si})")
                return
            if not (r is True or r is False or type(r) is str):
                rep.fail(name, "CHECKER_FRAGILE",
                         f"{where}check() returned {type(r).__name__} for got={json.dumps(g)} (sample {si})")
                return


# ----------------------------------------------------------------------------- phase 2: execution
def _contracts(spec):
    out = [("main", spec)]
    if isinstance(spec.get("variation"), dict) and "variation" in (spec.get("levels") or []):
        out.append(("variation", spec["variation"]))
    return out


def _plan_jobs(drill, args):
    jobs = []
    for cname, c in _contracts(drill.spec):
        cdir = drill.dir / "variation" if cname == "variation" else drill.dir
        t = c.get("timeout_s", 10)
        ref = _read(cdir / "reference.py") or ""
        jobs.append((drill, cname, "gencheck", dict(code=None, mode="gencheck", timeout=2 * t)))
        jobs.append((drill, cname, "ref", dict(code=ref, mode="submit", base_seed=args.seed, count=args.count,
                                               timeout=2 * t)))
        if c.get("rng_param") and c.get("compare") != "custom":
            jobs.append((drill, cname, "rng", dict(code=ref, mode="run", timeout=2 * t, user_rng_salt=1)))
        st = _read(cdir / "starter.py") or ""
        jobs.append((drill, cname, "starter_run", dict(code=st, mode="run", timeout=min(5, t))))
        jobs.append((drill, cname, "starter", dict(code=st, mode="submit", base_seed=args.seed, count=args.count,
                                                   timeout=min(5, t))))
        if cname == "main":
            sk = _read(cdir / "skeleton.py") or ""
            jobs.append((drill, cname, "skeleton", dict(code=sk, mode="submit", base_seed=args.seed,
                                                        count=args.count, timeout=min(5, t))))
    return jobs


def _exec(job):
    drill, cname, kind, kw = job
    level = "variation" if cname == "variation" else ("skeleton" if kind == "skeleton" else "template")
    try:
        return run_drill(drill, cname, level, kw.pop("code"), kw.pop("mode"), limiter=None, **kw)
    except Exception as e:
        return {"status": "internal_error", "internal_stage": "validate",
                "error": f"run_drill crashed: {type(e).__name__}: {e}", "cases": []}


def _fail_case(res):
    for c in res.get("cases") or []:
        if not c.get("passed"):
            return c
    return None


def _judge(rep, drill, cname, results, args):
    name = drill.id
    where = "variation: " if cname == "variation" else ""
    r = results
    g = r.get("gencheck")
    if g is not None:
        for e in g.get("errors", []):
            rep.fail(name, e.get("code", "GEN_JSON"), where + e.get("reason", ""))
    ref = r["ref"]
    st = ref.get("status")
    ref_ok = False
    if st == "timeout" or (st == "internal_error" and "did not finish" in (ref.get("error") or "")):
        rep.fail(name, "TIMEOUT_REF", f"{where}reference timed out ({_short(ref.get('error') or '')})")
    elif st != "accepted" or ref.get("sample_mismatch"):
        fc = _fail_case(ref)
        bits = [f"status={st}"]
        if ref.get("internal_stage"):
            bits.append(f"stage={ref['internal_stage']}")
        if ref.get("sample_mismatch"):
            bits.append("reference output differs from hand-authored sample output(s) "
                        + ", ".join(str(i + 1) for i in ref["sample_mismatch"]))
        if fc is not None:
            bits.append(f"case {fc.get('index')}")
            if fc.get("error"):
                bits.append("error: " + _short(fc["error"]))
            if "got" in fc:
                bits.append("got: " + _short(fc.get("got")))
                bits.append("expected: " + _short(fc.get("expected")))
        elif ref.get("error"):
            bits.append("error: " + _short(ref["error"]))
        rep.fail(name, "REF_FAIL", where + "; ".join(bits))
    else:
        ref_ok = True
        budget = 2000 * args.count / 200
        ms = ref.get("runtime_ms") or 0
        if ms > budget:
            rep.fail(name, "REF_SLOW", f"{where}reference user-phase {ms:.0f} ms for {args.count} cases "
                                       f"(budget {budget:.0f} ms); lower max_size")
    if not ref_ok:
        return          # starter/skeleton verdicts are meaningless against a broken reference
    if "rng" in r and r["rng"].get("status") != "accepted":
        fc = _fail_case(r["rng"])
        idx = fc.get("index") if fc else "?"
        rep.fail(name, "RNG_COMPARE", f"{where}output depends on rng consumption (case {idx}); "
                                      f"make it rng-independent or use compare \"custom\"")
    sr = r["starter_run"]
    if sr.get("status") == "accepted":
        rep.fail(name, "STARTER_PASSES_SAMPLES",
                 f"{where}unmodified starter passes all samples on Run; add a sample it fails")
    for kind, prefix in (("starter_run", "STARTER"), ("starter", "STARTER"), ("skeleton", "SKELETON")):
        if kind not in r:
            continue
        x = r[kind]
        s = x.get("status")
        if s == "internal_error":
            if x.get("internal_stage") == "checker":
                rep.fail(name, "CHECKER_FRAGILE", f"{where}{kind} run: {_short(x.get('error') or '')}")
            else:
                rep.fail(name, f"{prefix}_INTERNAL",
                         f"{where}stage={x.get('internal_stage')}: {_short(x.get('error') or '')}")
        elif s == "timeout":
            rep.fail(name, f"{prefix}_TIMEOUT", f"{where}unmodified {prefix.lower()} must fail fast, not loop")
        elif s == "accepted" and kind != "starter_run":
            rep.fail(name, f"{prefix}_PASSES", f"{where}" + ("starter passes" if prefix == "STARTER" else "skeleton passes"))


# ----------------------------------------------------------------------------- main
def _selected(glob, did, gid, dirname, groupdir):
    if not glob:
        return True
    cands = [did, gid, (gid or "").lower(), dirname, groupdir]
    return any(x and fnmatch.fnmatchcase(x, glob) for x in cands)


def run(args):
    t_start = time.time()
    rep = Report()
    drills_root = Path(args.root) if args.root else catalog.DRILLS_ROOT
    groups_file = Path(args.groups) if args.groups else catalog.GROUPS_FILE
    if not drills_root.is_absolute():
        drills_root = ROOT / drills_root
    if not groups_file.is_absolute():
        groups_file = ROOT / groups_file
    gdoc = json.loads(lp(groups_file).read_text(encoding="utf-8"))
    patterns = json.loads(lp(catalog.PATTERNS_FILE).read_text(encoding="utf-8"))
    groups = catalog.resolve_groups(gdoc, patterns)
    coverage_ids = {c["id"] for c in gdoc["coverage"]}

    dirs = _discover(drills_root)
    if not lp(drills_root).is_dir():
        print(f"note: {strip_lp(drills_root)} not found (0 drills)")
    valid = []            # catalog.Drill objects that passed the structural checks
    all_specs = []        # (dir, spec) for every parseable spec (for aggregates)
    orders = set()
    ids_seen = {}
    probe_idx = 0
    for ddir in dirs:
        dname, gdir, tdir = ddir.name, ddir.parent.name, ddir.parent.parent.name
        raw = _read(ddir / "spec.json")
        try:
            spec = json.loads(raw) if raw is not None else None
        except ValueError as e:
            spec = None
            if _selected(args.only, dname, None, dname, gdir):
                rep.fail(dname, "SCHEMA", f"spec.json is not valid JSON: {e}")
            continue
        if type(spec) is not dict:
            if _selected(args.only, dname, None, dname, gdir):
                rep.fail(dname, "SCHEMA", "spec.json must be a JSON object")
            continue
        did = spec.get("id") if type(spec.get("id")) is str else dname
        gid = spec.get("group") if type(spec.get("group")) is str else None
        sel = _selected(args.only, did, gid, dname, gdir)
        all_specs.append((ddir, spec, sel))
        if not sel:
            # still register order so collisions with unselected drills are detected
            if gid is not None and type(spec.get("order")) is int:
                orders.add((gid, spec["order"]))
            continue
        has_chk = {"main": os.path.isfile(lp(ddir / "checker.py")),
                   "variation": os.path.isfile(lp(ddir / "variation" / "checker.py"))}
        errs = validate_spec(spec, groups=groups, patterns=patterns, coverage_ids=coverage_ids,
                             contract_dir_has_checker=has_chk, orders_seen=orders)
        structural = False
        for e in errs:
            if e.startswith("unknown pattern id"):
                rep.fail(did, "PATTERN", e)
            elif e.startswith("unknown group"):
                rep.fail(did, "UNKNOWN_GROUP", e)
                structural = True
            else:
                rep.fail(did, "SCHEMA", e)
                structural = True
        if did in ids_seen:
            rep.fail(did, "DUP_ID", f"id also used by {strip_lp(ids_seen[did])}")
            structural = True
        else:
            ids_seen[did] = ddir
        if dname != did or (gid and gdir != gid.lower()) or tdir != spec.get("track"):
            rep.fail(did, "DIR_MISMATCH", f"directory {tdir}/{gdir}/{dname} must be "
                                          f"{spec.get('track')}/{(gid or '?').lower()}/{did}")
            structural = True
        # files
        for f in MAIN_FILES:
            if not os.path.isfile(lp(ddir / f)):
                rep.fail(did, "FILES", f"missing {f}")
                structural = True
        vdir = ddir / "variation"
        has_vdir = os.path.isdir(lp(vdir))
        has_vspec = isinstance(spec.get("variation"), dict)
        if has_vdir != has_vspec:
            rep.fail(did, "FILES", "variation/ directory and spec 'variation' object must both exist or both be absent")
            structural = True
        if has_vdir and has_vspec:
            for f in VAR_FILES:
                if not os.path.isfile(lp(vdir / f)):
                    rep.fail(did, "FILES", f"missing variation/{f}")
                    structural = True
        for cname, c in _contracts(spec):
            cdir = vdir if cname == "variation" else ddir
            want = c.get("compare") == "custom"
            if want != os.path.isfile(lp(cdir / "checker.py")):
                rep.fail(did, "FILES", f"{'variation/' if cname == 'variation' else ''}checker.py must exist iff compare is custom")
                structural = True
        # text checks
        _check_md(rep, did, ddir / "drill.md", "")
        _check_placeholders(rep, did, ddir, "", ["drill.md", "reference.py", "gen.py", "checker.py"])
        _compile(rep, did, ddir / "starter.py", "STARTER_COMPILE", "")
        if _compile(rep, did, ddir / "skeleton.py", "SKELETON_COMPILE", ""):
            if "TODO" not in (_read(ddir / "skeleton.py") or ""):
                rep.fail(did, "SKELETON_NO_TODO", "skeleton.py has no TODO blank")
        if TODO_RX.search(_read(ddir / "starter.py") or ""):
            rep.fail(did, "STARTER_TODO", "starter.py contains TODO (Template must stay distinct from Skeleton)")
        if has_vdir and has_vspec:
            _check_md(rep, did, vdir / "drill.md", "variation: ")
            _check_placeholders(rep, did, vdir, "variation: ", ["drill.md", "reference.py", "gen.py", "checker.py"])
            _compile(rep, did, vdir / "starter.py", "STARTER_COMPILE", "variation: ")
            if TODO_RX.search(_read(vdir / "starter.py") or ""):
                rep.fail(did, "STARTER_TODO", "variation/starter.py contains TODO")
        if structural:
            continue
        for cname, c in _contracts(spec):
            if c.get("compare") == "custom":
                probe_idx += 1
                _probe_checker(rep, did, vdir if cname == "variation" else ddir, c,
                               "variation: " if cname == "variation" else "", probe_idx)
        grp = groups[gid]
        valid.append(catalog.Drill(id=did, dir=lp(ddir), spec=spec, track=spec["track"], topic=grp["topic"],
                                   group=gid, levels=list(spec["levels"]), has_variation="variation" in spec["levels"]))

    # ---- phase 2
    jobs = []
    for d in valid:
        jobs.extend(_plan_jobs(d, args))
    print(f"validating {len(valid)} drill(s): {len(jobs)} subprocess jobs, --jobs {args.jobs}", flush=True)
    results = {}
    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as ex:
        for job, res in zip(jobs, ex.map(_exec, jobs)):
            results.setdefault((job[0].id, job[1]), {})[job[2]] = res
    for d in valid:
        for cname, _ in _contracts(d.spec):
            _judge(rep, d, cname, results.get((d.id, cname), {}), args)

    # ---- phase 3
    if args.only:
        print(f"--only {args.only!r}: skipped aggregate COUNT / NO_VARIATION / COVERAGE checks")
    counts = {gid: 0 for gid in groups}
    varis = {gid: 0 for gid in groups}
    covered = set()
    for ddir, spec, sel in all_specs:
        gid = spec.get("group")
        if gid not in groups:
            continue        # reported as UNKNOWN_GROUP in phase 1
        counts[gid] += 1
        varis[gid] += isinstance(spec.get("variation"), dict)
        for x in (spec.get("covers") or []):
            covered.add(x)
        v = spec.get("variation")
        if isinstance(v, dict):
            for x in (v.get("covers") or []):
                covered.add(x)
    if not args.only:
        for gid in groups:
            if not (3 <= counts[gid] <= 6):
                rep.fail(gid, "COUNT", f"group has {counts[gid]} drills (need 3..6)")
            if varis[gid] == 0:
                rep.fail(gid, "NO_VARIATION", "no drill in this group has a variation")
        for c in gdoc["coverage"]:
            if c["id"] not in covered:
                rep.fail(c["id"], "COVERAGE", f"not covered (owner {c.get('owner')})")
    # NEW_PATTERN (AC8)
    for k in sorted(NEW_IDS):
        e = patterns.get(k)
        if not isinstance(e, dict) or not all(isinstance(e.get(f), str) and e.get(f).strip()
                                              for f in ("topic", "name", "technique")):
            rep.fail(k, "NEW_PATTERN", "new pattern id missing or without topic/name/technique")
    orig = {k: v for k, v in patterns.items() if k not in NEW_IDS}
    h = hashlib.sha256(json.dumps(orig, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
                       .encode("utf-8")).hexdigest()
    if len(orig) != 60 or h != ORIG_SHA256:
        rep.fail("patterns.json", "NEW_PATTERN", "original pattern ids modified")

    # ---- output
    for name, code, reason in rep.fails:
        print(f"FAIL {name} {code}: {reason}")
    print()
    by_track, by_topic = {}, {}
    for ddir, spec, sel in all_specs:
        gid = spec.get("group")
        if gid not in groups:
            continue
        g = groups[gid]
        by_track[g["track"]] = by_track.get(g["track"], 0) + 1
        key = f"{g['track']}/{g['topic']}"
        by_topic[key] = by_topic.get(key, 0) + 1
    print("Drills per track:")
    for t in gdoc["tracks"]:
        print(f"  {t['id']:<10} {by_track.get(t['id'], 0)}")
    print("Drills per topic:")
    for k in sorted(by_topic):
        print(f"  {k:<50} {by_topic[k]}")
    print("Drills per group (count / with variation):")
    for gid in groups:
        if args.only and not counts[gid]:
            continue
        flag = "" if 3 <= counts[gid] <= 6 and varis[gid] >= 1 else "   <-- out of range"
        print(f"  {gid:<14} {counts[gid]} / {varis[gid]}{flag}")
    print(f"Coverage: {len(covered & coverage_ids)}/{len(coverage_ids)} covered")
    print(f"Total drills: {sum(by_track.values())}, variations: {sum(varis.values())}, "
          f"validated: {len(valid)}, time {time.time() - t_start:.1f}s")
    print(f"{len(rep.fails)} failures")
    return 1 if rep.fails else 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m playground.validate", description=__doc__.splitlines()[0])
    ap.add_argument("--jobs", type=int, default=min(8, os.cpu_count() or 1))
    ap.add_argument("--only", default=None, help="fnmatch glob on drill id, group id or group dir (case-sensitive)")
    ap.add_argument("--seed", type=int, default=20260101)
    ap.add_argument("--count", type=int, default=200)
    ap.add_argument("--root", default=None, help="drills root (default playground/drills)")
    ap.add_argument("--groups", default=None, help="groups.json (default playground/groups.json)")
    args = ap.parse_args(argv)
    sys.dont_write_bytecode = True
    try:
        return run(args)
    except Exception:
        traceback.print_exc()
        print("validate crashed")
        return 2


if __name__ == "__main__":
    sys.exit(main())
