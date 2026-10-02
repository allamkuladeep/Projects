"""validate.main against the clean fixture and mutated temp copies (design §9, §12)."""
import contextlib
import io
import json
import os
import shutil
import unittest

from core.paths import lp
from playground import validate
from playground.runner import run_drill
from tests.pg_helpers import FIX_DRILLS, FIX_GROUPS, make_drill, read, temp_copy_of_fixture, write


def run_validate(root, groups, *extra):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = validate.main(["--root", str(root), "--groups", str(groups), "--jobs", "4", "--count", "20", *extra])
    return code, out.getvalue()


class ValidateTests(unittest.TestCase):
    def assertFailCode(self, text, drill, code, needle=None):
        lines = [ln for ln in text.splitlines() if ln.startswith(f"FAIL {drill} {code}:")]
        self.assertTrue(lines, f"expected FAIL {drill} {code}\n{text}")
        if needle:
            self.assertTrue(any(needle in ln for ln in lines), lines)

    def mutate(self, edit, only=None):
        """Copy the fixture, apply edit(drills_root), validate, return (exit code, output)."""
        with temp_copy_of_fixture() as (droot, gfile):
            edit(droot)
            args = ["--only", only] if only else []
            return run_validate(droot, gfile, *args)

    def test_clean_fixture(self):
        code, out = run_validate(FIX_DRILLS, FIX_GROUPS)
        self.assertEqual(code, 0, out)
        self.assertEqual(out.strip().splitlines()[-1], "0 failures")
        self.assertIn("Coverage: 3/3 covered", out)
        self.assertIn("FXA            3 / 1", out)
        for dirpath, dirnames, _ in os.walk(lp(FIX_DRILLS)):
            self.assertNotIn("__pycache__", dirnames, dirpath)

    def test_pass_reference(self):
        def edit(r):
            write(r / "ds/fxa/fxa-func/reference.py", "def count_distinct(nums):\n    pass\n")
        code, out = self.mutate(edit, "fxa-func")
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fxa-func", "REF_FAIL")

    def test_global_random_gen(self):
        def edit(r):
            write(r / "ds/fxa/fxa-func/gen.py",
                  "import random\n\ndef gen(rng, size):\n    return {'nums': [random.randint(0, 9) for _ in range(size)]}\n")
        code, out = self.mutate(edit, "fxa-func")
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fxa-func", "GEN_NONDET")

    def test_starter_equals_reference(self):
        def edit(r):
            d = r / "ds/fxa/fxa-func"
            write(d / "starter.py", read(d / "reference.py"))
        code, out = self.mutate(edit, "fxa-func")
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fxa-func", "STARTER_PASSES", "starter passes")

    def test_looping_skeleton(self):
        def edit(r):
            write(r / "ds/fxa/fxa-func/skeleton.py",
                  "def count_distinct(nums):\n    # TODO: loop forever\n    while True:\n        pass\n")
        code, out = self.mutate(edit, "fxa-func")
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fxa-func", "SKELETON_TIMEOUT")

    def test_fragile_checker(self):
        def edit(r):
            write(r / "ds/fxb/fxb-custom/checker.py",
                  "def check(inp, got, expected):\n    pos = {}\n    for i, u in enumerate(got):\n        pos[u] = i\n"
                  "    return all(pos[a] < pos[b] for a, b in inp['edges'])\n")
        code, out = self.mutate(edit, "fxb-custom")
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fxb-custom", "CHECKER_FRAGILE")

    def test_unknown_pattern(self):
        def edit(r):
            p = r / "ds/fxa/fxa-class/spec.json"
            s = json.loads(read(p))
            s["pattern_ids"] = ["HASH", "NOT_A_PATTERN"]
            write(p, json.dumps(s))
        code, out = self.mutate(edit, "fxa-class")
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fxa-class", "PATTERN")

    def test_removed_coverage_tag(self):
        def edit(r):
            p = r / "ds/fxa/fxa-func/spec.json"
            s = json.loads(read(p))
            s["covers"] = []
            write(p, json.dumps(s))
        code, out = self.mutate(edit)
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fx.one", "COVERAGE", "not covered")

    def test_group_below_three(self):
        code, out = self.mutate(lambda r: shutil.rmtree(lp(r / "ds/fxa/fxa-inplace")))
        self.assertEqual(code, 1)
        self.assertFailCode(out, "FXA", "COUNT")

    def test_starter_passes_samples(self):
        def edit(r):
            p = r / "ds/fxa/fxa-inplace/spec.json"
            s = json.loads(read(p))
            s["samples"] = [{"input": {"nums": [4]}, "output": [4]}, {"input": {"nums": []}, "output": []}]
            write(p, json.dumps(s))
            v = r / "ds/fxa/fxa-func/variation"
            write(v / "starter.py", read(v / "reference.py"))
        code, out = self.mutate(edit, "fxa-[fi]*")
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fxa-inplace", "STARTER_PASSES_SAMPLES")
        self.assertFailCode(out, "fxa-func", "STARTER_PASSES_SAMPLES", "variation:")

    def test_ref_slow(self):
        def edit(r):
            write(r / "ds/fxa/fxa-func/reference.py",
                  "import time\n\ndef count_distinct(nums):\n    time.sleep(0.02)\n    return len(set(nums))\n")
        code, out = self.mutate(edit, "fxa-func")
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fxa-func", "REF_SLOW", "budget 200 ms")

    def test_starter_todo(self):
        def edit(r):
            p = r / "ds/fxa/fxa-class/starter.py"
            write(p, read(p) + "\n# TODO: write it\n")
        code, out = self.mutate(edit, "fxa-class")
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fxa-class", "STARTER_TODO")

    def test_rng_compare(self):
        def edit(r):
            d = r / "ds/fxb/fxb-rng"
            os.remove(lp(d / "checker.py"))
            write(d / "reference.py", "def sample_k(stream, k, rng):\n    res = list(stream)\n"
                                      "    rng.shuffle(res)\n    return res[:k]\n")
            s = json.loads(read(d / "spec.json"))
            s["compare"] = "exact"
            s["samples"] = [{"input": {"stream": [1, 2, 3, 4, 5, 6, 7, 8], "k": 4}, "output": None},
                            {"input": {"stream": [9, 8, 7, 6, 5], "k": 3}, "output": None}]
            write(d / "spec.json", json.dumps(s))
            # hand-authored outputs = what the reference produces with the sample rng
            res = run_drill(make_drill(d), "main", "template", read(d / "reference.py"), "run", limiter=None)
            for smp, case in zip(s["samples"], res["cases"]):
                smp["output"] = case["expected"]
            write(d / "spec.json", json.dumps(s))
        code, out = self.mutate(edit, "fxb-rng")
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fxb-rng", "RNG_COMPARE")
        self.assertNotIn("REF_FAIL", out)

    def test_class_gen_over_op_cap(self):
        def edit(r):
            write(r / "ds/fxa/fxa-class/gen.py",
                  "def gen(rng, size):\n    ops, args = ['KeyCounter'], [[]]\n    for _ in range(size):\n"
                  "        ops.append('get')\n        args.append(['a'])\n    return {'ops': ops, 'args': args}\n")
        code, out = self.mutate(edit, "fxa-class")
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fxa-class", "GEN_JSON", "2001 ops")

    def test_placeholder_and_drill_md(self):
        def edit(r):
            d = r / "ds/fxb/fxb-cycle"
            write(d / "drill.md", read(d / "drill.md").replace("## Examples", "## Example") + "\nTBD\n")
        code, out = self.mutate(edit, "fxb-cycle")
        self.assertEqual(code, 1)
        self.assertFailCode(out, "fxb-cycle", "PLACEHOLDER")
        self.assertFailCode(out, "fxb-cycle", "DRILL_MD", "## Examples")

    def test_crash_exits_2(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = validate.main(["--root", str(FIX_DRILLS), "--groups", str(FIX_GROUPS) + ".missing"])
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
