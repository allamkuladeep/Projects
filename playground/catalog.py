"""In-memory catalog of playground drills (design §8).

DRILLS_ROOT / GROUPS_FILE / PATTERNS_FILE are module attributes so tests can patch them.
"""
import json
import os
import threading
from dataclasses import dataclass, field
from pathlib import Path

from core.paths import lp, strip_lp
from playground.schema import validate_spec

ROOT = Path(__file__).resolve().parent.parent
DRILLS_ROOT = ROOT / "playground" / "drills"
GROUPS_FILE = ROOT / "playground" / "groups.json"
PATTERNS_FILE = ROOT / "data" / "patterns.json"
LEVELS = ("skeleton", "template", "variation")


class CatalogError(Exception):
    """groups.json or patterns.json missing/invalid: fatal for the playground only."""


@dataclass
class Drill:
    id: str
    dir: Path
    spec: dict
    track: str
    topic: str
    group: str
    levels: list
    has_variation: bool

    def contract(self, level):
        if level == "variation":
            return "variation", self.spec["variation"]
        return "main", self.spec


@dataclass
class Catalog:
    tracks: list
    groups: dict                 # id -> group dict (with topic/name/technique resolved), groups.json order
    group_order: list
    coverage: list
    patterns: dict
    drills: dict                 # id -> Drill, in (group order, spec.order)
    warnings: list = field(default_factory=list)


_lock = threading.Lock()
_cache = {"sig": None, "cat": None}


def _spec_files():
    """Sorted list of spec.json paths at <root>/<track>/<group>/<drill>/spec.json, or None if root is missing."""
    root = lp(DRILLS_ROOT)
    if not root.is_dir():
        return None
    out = []
    for t in sorted(os.scandir(root), key=lambda e: e.name):
        if not t.is_dir():
            continue
        for g in sorted(os.scandir(t.path), key=lambda e: e.name):
            if not g.is_dir():
                continue
            for d in sorted(os.scandir(g.path), key=lambda e: e.name):
                if d.is_dir():
                    sp = os.path.join(d.path, "spec.json")
                    if os.path.isfile(sp):
                        out.append(Path(sp))
    return out


def _mtime(p):
    try:
        return os.stat(lp(p)).st_mtime
    except OSError as e:
        raise CatalogError(f"{strip_lp(p)}: {e.strerror or e}") from e


def _signature(specs):
    m = max(_mtime(GROUPS_FILE), _mtime(PATTERNS_FILE))
    if specs:
        for s in specs:
            try:
                m = max(m, os.stat(s).st_mtime)
            except OSError:
                pass
    return (len(specs) if specs else 0, m, str(DRILLS_ROOT), str(GROUPS_FILE), str(PATTERNS_FILE))


def load_groups():
    """-> (groups.json dict, patterns dict). Raises CatalogError on any load/structure failure."""
    try:
        g = json.loads(lp(GROUPS_FILE).read_text(encoding="utf-8"))
        p = json.loads(lp(PATTERNS_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise CatalogError(f"{type(e).__name__}: {e}") from e
    try:
        if type(g) is not dict or type(p) is not dict:
            raise ValueError("groups.json and patterns.json must be JSON objects")
        if type(g.get("groups")) is not list or type(g.get("tracks")) is not list or type(g.get("coverage")) is not list:
            raise ValueError("groups.json needs 'tracks', 'groups' and 'coverage' lists")
        for x in g["groups"]:
            if type(x) is not dict or type(x.get("id")) is not str or x.get("track") not in ("ds", "patterns"):
                raise ValueError(f"bad group entry {x!r}")
            if x["track"] == "patterns" and x["id"] not in p:
                raise ValueError(f"pattern group {x['id']} not in patterns.json")
        for x in g["coverage"]:
            if type(x) is not dict or type(x.get("id")) is not str:
                raise ValueError(f"bad coverage entry {x!r}")
    except ValueError as e:
        raise CatalogError(str(e)) from e
    return g, p


def resolve_groups(g, patterns):
    out = {}
    for x in g["groups"]:
        if x["track"] == "patterns":
            pe = patterns[x["id"]]
            out[x["id"]] = {"id": x["id"], "track": "patterns", "bucket": x.get("bucket"), "topic": pe["topic"],
                            "name": pe["name"], "technique": pe["technique"], "pattern_ids": [x["id"]]}
        else:
            out[x["id"]] = dict(x)
    return out


def _build(specs):
    g, patterns = load_groups()
    groups = resolve_groups(g, patterns)
    coverage_ids = {c["id"] for c in g["coverage"]}
    warnings = []
    found = []
    if specs is None:
        warnings.append("playground/drills/ not found")
        specs = []
    orders = set()
    seen = set()
    for sp in specs:
        ddir = sp.parent
        rel = strip_lp(ddir)
        try:
            spec = json.loads(lp(sp).read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            warnings.append(f"skipped {rel}: unreadable spec.json ({e})")
            continue
        has_chk = {"main": os.path.isfile(lp(ddir / "checker.py")),
                   "variation": os.path.isfile(lp(ddir / "variation" / "checker.py"))}
        errs = validate_spec(spec, groups=groups, patterns=patterns, coverage_ids=coverage_ids,
                             contract_dir_has_checker=has_chk, orders_seen=orders)
        if errs:
            warnings.append(f"skipped {rel}: {errs[0]}" + (f" (+{len(errs) - 1} more)" if len(errs) > 1 else ""))
            continue
        did = spec["id"]
        if ddir.name != did or ddir.parent.name != spec["group"].lower() or ddir.parent.parent.name != spec["track"]:
            warnings.append(f"skipped {rel}: directory does not match id/group/track")
            continue
        if did in seen:
            warnings.append(f"skipped {rel}: duplicate id {did}")
            continue
        seen.add(did)
        grp = groups[spec["group"]]
        found.append(Drill(id=did, dir=lp(ddir), spec=spec, track=spec["track"], topic=grp["topic"],
                           group=spec["group"], levels=list(spec["levels"]),
                           has_variation="variation" in spec["levels"]))
    gidx = {gid: i for i, gid in enumerate(groups)}
    found.sort(key=lambda d: (gidx[d.group], d.spec["order"]))
    return Catalog(tracks=g["tracks"], groups=groups, group_order=list(groups), coverage=g["coverage"],
                   patterns=patterns, drills={d.id: d for d in found}, warnings=warnings)


def get_catalog() -> Catalog:
    with _lock:
        specs = _spec_files()
        sig = _signature(specs)
        if _cache["sig"] != sig or _cache["cat"] is None:
            cat = _build(specs)          # a failure raises and is not cached
            _cache["sig"], _cache["cat"] = sig, cat
        return _cache["cat"]


def reset_cache():
    with _lock:
        _cache["sig"], _cache["cat"] = None, None


# ----------------------------------------------------------------------------- mastery (A5)
def mastery(cat: Catalog, drills_progress: dict) -> dict:
    """-> {group_id: {"passed", "total", "by_level": {L: {"passed", "total"}}}}"""
    out = {gid: {"passed": 0, "total": 0, "by_level": {L: {"passed": 0, "total": 0} for L in LEVELS}}
           for gid in cat.groups}
    for d in cat.drills.values():
        m = out[d.group]
        e = drills_progress.get(d.id) or {}
        m["total"] += 1
        m["passed"] += (e.get("passes") or 0) > 0
        lv = e.get("levels_passed") if type(e.get("levels_passed")) is dict else {}
        for L in d.levels:
            m["by_level"][L]["total"] += 1
            m["by_level"][L]["passed"] += bool(lv.get(L))
    return out
