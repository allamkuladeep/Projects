"""Shared helpers for the playground tests (not a test module)."""
import contextlib
import json
import shutil
import tempfile
from pathlib import Path

from core.paths import lp

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "tests" / "fixtures" / "playground"
FIX_DRILLS = FIXTURE / "drills"
FIX_GROUPS = FIXTURE / "groups.json"


def read(p):
    return lp(p).read_text(encoding="utf-8")


def write(p, text):
    p = lp(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def fixture_dir(drill_id):
    group = drill_id.split("-")[0]
    return FIX_DRILLS / "ds" / group / drill_id


@contextlib.contextmanager
def patched_catalog(drills_root=FIX_DRILLS, groups_file=FIX_GROUPS):
    import playground.catalog as c
    old = (c.DRILLS_ROOT, c.GROUPS_FILE)
    c.DRILLS_ROOT, c.GROUPS_FILE = Path(drills_root), Path(groups_file)
    c.reset_cache()
    try:
        yield c
    finally:
        c.DRILLS_ROOT, c.GROUPS_FILE = old
        c.reset_cache()


def fixture_drill(drill_id):
    with patched_catalog() as c:
        return c.get_catalog().drills[drill_id]


def make_drill(spec_dir):
    """Drill object for a spec directory outside the catalog (temp fixtures)."""
    from playground.catalog import Drill
    spec = json.loads(read(Path(spec_dir) / "spec.json"))
    return Drill(id=spec["id"], dir=lp(spec_dir), spec=spec, track=spec["track"], topic="Fixture",
                 group=spec["group"], levels=spec["levels"], has_variation="variation" in spec["levels"])


@contextlib.contextmanager
def temp_copy_of_fixture():
    """A temp copy of tests/fixtures/playground -> (drills_root, groups_file)."""
    tmp = tempfile.mkdtemp(prefix="pgfx_")
    try:
        shutil.copytree(lp(FIXTURE), lp(Path(tmp) / "fx"))
        yield Path(tmp) / "fx" / "drills", Path(tmp) / "fx" / "groups.json"
    finally:
        shutil.rmtree(lp(tmp), ignore_errors=True)


HEADER = "from typing import List, Optional\nfrom core.structures import ListNode, TreeNode\n\n\n"
DRILL_MD = ("# T\n\n**Easy** · x\n\n## Goal\ng\n\n## Contract\nc\n\n## Edge cases\ne\n\n## Examples\nx\n\n"
            "## Constraints\nk\n\n## Target complexity\nO(n)\n")


def write_temp_drill(base, spec, files):
    """Write a minimal drill dir under base/<track>/<group dir>/<id>/ and return its path."""
    d = Path(base) / spec["track"] / spec["group"].lower() / spec["id"]
    write(d / "spec.json", json.dumps(spec))
    write(d / "drill.md", DRILL_MD)
    for name, text in files.items():
        write(d / name, text)
    return d
