"""Integration tests: playground.runner.run_drill -> driver subprocess, against the fixture drills."""
import json
import shutil
import tempfile
import time
import unittest
from pathlib import Path

from core.paths import lp
from playground.runner import run_drill
from tests.pg_helpers import HEADER, fixture_dir, fixture_drill, make_drill, read, write_temp_drill

SEED = 424242


def bad(drill_id, name):
    return read(fixture_dir(drill_id) / "bad" / name)


def ref(drill_id, variation=False):
    d = fixture_dir(drill_id)
    return read((d / "variation" if variation else d) / "reference.py")


def run(drill_id, code, mode="run", contract="main", level="template", **kw):
    kw.setdefault("limiter", None)
    return run_drill(fixture_drill(drill_id), contract, level, code, mode, **kw)


def fn_spec(did, params, **extra):
    s = {"schema": 1, "id": did, "title": did, "track": "ds", "group": "FXA", "topic": "Fixture",
         "pattern_ids": ["HASH"], "covers": [], "order": 50, "difficulty": "Easy", "companies": ["google"],
         "levels": ["skeleton", "template"], "hints": ["h"], "complexity": {"time": "O(n)", "space": "O(n)"},
         "kind": "function", "entry": "f", "params": params, "compare": "exact", "max_size": 50, "timeout_s": 5}
    s.update(extra)
    return s


class DriverIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="pgdrv_"))

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(lp(cls.tmp), ignore_errors=True)

    # ---- basic verdicts
    def test_reference_accepted_run_and_submit(self):
        for did, contract in [("fxa-func", "main"), ("fxa-func", "variation"), ("fxa-class", "main"),
                              ("fxa-inplace", "main"), ("fxb-custom", "main"), ("fxb-cycle", "main"),
                              ("fxb-rset", "main")]:
            with self.subTest(drill=did, contract=contract):
                code = ref(did, contract == "variation")
                r = run(did, code, "run", contract=contract)
                self.assertEqual(r["status"], "accepted", r.get("error"))
                self.assertIsNone(r["base_seed"])
                self.assertEqual(r["passed"], r["total"])
                self.assertTrue(all(c["kind"] == "sample" for c in r["cases"]))
                s = run(did, code, "submit", contract=contract, base_seed=SEED, count=30)
                self.assertEqual(s["status"], "accepted", s.get("error"))
                self.assertEqual(s["total"], len(fixture_drill(did).contract(
                    "variation" if contract == "variation" else "template")[1]["samples"]) + 30)
                self.assertEqual(s["passed"], s["total"])
                self.assertEqual(s["base_seed"], SEED)
                self.assertEqual(s["count"], 30)
                self.assertEqual(s["level"], "template")
                self.assertIsInstance(s["wall_ms"], int)

    def test_default_count_is_100(self):
        r = run("fxa-func", ref("fxa-func"), "submit")
        self.assertEqual(r["status"], "accepted")
        self.assertEqual(r["total"], 102)
        self.assertEqual(r["count"], 100)
        self.assertLessEqual(r["base_seed"], 2**53 - 1)

    def test_starter_run_fails_with_chip_per_sample(self):
        r = run("fxa-func", read(fixture_dir("fxa-func") / "starter.py"))
        self.assertEqual(r["status"], "wrong_answer")
        self.assertEqual(len(r["cases"]), 2)
        self.assertTrue(all("expected" in c and "got" in c for c in r["cases"]))

    def test_custom_cases_get_reference_expected(self):
        r = run("fxa-func", ref("fxa-func"), cases=[{"nums": [9, 9, 8]}])
        self.assertEqual(r["status"], "accepted")
        self.assertEqual(r["cases"][0]["kind"], "custom")
        self.assertEqual(r["cases"][0]["expected"], 2)
        r = run("fxa-func", ref("fxa-func"), cases=[{"nums": [1, 2, 2, 3]}])
        self.assertEqual(r["cases"][0]["kind"], "sample")

    # ---- reproducibility (AC24)
    def test_wrong_at_large_size_reproduces_with_seed(self):
        code = bad("fxa-func", "wrong_large.py")
        a = run("fxa-func", code, "submit", base_seed=SEED, count=100)
        self.assertEqual(a["status"], "wrong_answer")
        fc = a["cases"][-1]
        self.assertEqual(fc["index"], a["first_failure"])
        self.assertEqual(fc["kind"], "random")
        self.assertGreaterEqual(fc["size"], 100)
        for k in ("input", "expected", "got", "stdout", "seed"):
            self.assertIn(k, fc)
        self.assertIn("debug: n =", fc["stdout"])
        self.assertEqual(fc["got"], fc["expected"] + 1)
        # the browser sees JSON numbers as doubles: the seed must survive that round trip exactly
        seed_js = int(float(json.loads(json.dumps(a["base_seed"]))))
        b = run("fxa-func", code, "submit", base_seed=seed_js, count=100)
        self.assertEqual(b["first_failure"], a["first_failure"])
        self.assertEqual(b["cases"][-1]["input"], fc["input"])
        self.assertEqual(b["cases"][-1]["seed"], fc["seed"])

    def test_large_user_seed_echoed_as_string_and_reproduces(self):
        import playground.api as api
        seed = api._seed({"seed": "9007199254740993"})
        self.assertEqual(seed, 2**53 + 1)
        code = bad("fxa-func", "wrong_large.py")
        a = run("fxa-func", code, "submit", base_seed=seed, count=60)
        self.assertEqual(a["base_seed"], "9007199254740993")
        b = run("fxa-func", code, "submit", base_seed=api._seed({"seed": a["base_seed"]}), count=60)
        self.assertEqual(a["first_failure"], b["first_failure"])
        self.assertEqual(a["cases"][-1]["input"], b["cases"][-1]["input"])
        self.assertLessEqual(a["cases"][-1]["seed"], 2**53 - 1)

    # ---- user faults
    def test_compile_error(self):
        r = run("fxa-func", bad("fxa-func", "syntax_error.py"))
        self.assertEqual(r["status"], "compile_error")
        self.assertIn("SyntaxError", r["error"])
        self.assertIn("user.py", r["error"])

    def test_missing_entry_is_compile_error(self):
        r = run("fxa-func", "def other():\n    return 1\n")
        self.assertEqual(r["status"], "compile_error")
        self.assertIn("count_distinct", r["error"])

    def test_runtime_error_traceback_is_user_only(self):
        r = run("fxa-func", bad("fxa-func", "raises.py"))
        self.assertEqual(r["status"], "runtime_error")
        err = r["cases"][0]["error"]
        self.assertIn("boom from user code", err)
        self.assertIn("helper", err)
        self.assertNotIn("driver.py", err)
        self.assertNotIn("\\\\?\\", err)

    def test_input_call_is_runtime_error_fast(self):
        t0 = time.time()
        r = run("fxa-func", bad("fxa-func", "input_call.py"))
        self.assertEqual(r["status"], "runtime_error")
        self.assertIn("EOFError", r["cases"][0]["error"])
        self.assertLess(time.time() - t0, 4)

    def test_timeout_names_the_case(self):
        t0 = time.time()
        r = run("fxa-func", bad("fxa-func", "infinite_loop.py"), "submit", base_seed=SEED, timeout=2)
        self.assertEqual(r["status"], "timeout")
        self.assertEqual(r["timeout_case"]["index"], 0)
        self.assertIn("Time Limit Exceeded", r["error"])
        self.assertLess(time.time() - t0, 2 + 2)

    def test_abrupt_exit_is_runtime_error(self):
        r = run("fxa-func", bad("fxa-func", "os_exit.py"))
        self.assertEqual(r["status"], "runtime_error")
        self.assertIn("exited abruptly (code 3)", r["error"])

    def test_input_mutation_does_not_affect_expected(self):
        r = run("fxa-func", bad("fxa-func", "mutates_input.py"), "submit", base_seed=SEED, count=20)
        self.assertEqual(r["status"], "accepted")

    def test_class_runtime_error_mid_sequence(self):
        r = run("fxa-class", bad("fxa-class", "raise_at_discard.py"))
        c = r["cases"][0]
        self.assertEqual(r["status"], "runtime_error")
        self.assertEqual(c["op_index"], 4)
        self.assertEqual(c["got"], [None, None, None, 2])
        self.assertIn("KeyError", c["error"])

    def test_class_wrong_answer_op_index(self):
        r = run("fxa-class", bad("fxa-class", "wrong_get.py"))
        c = r["cases"][0]
        self.assertEqual(c["status"], "wrong_answer")
        self.assertEqual(c["op_index"], 3)
        self.assertEqual(c["expected"], [None, None, None, 2, True, 1, 0])

    def test_node_index_foreign_node(self):
        r = run("fxb-cycle", bad("fxb-cycle", "foreign_node.py"))
        self.assertEqual(r["status"], "wrong_answer")
        self.assertEqual(r["cases"][0]["got"], "<foreign node>")

    # ---- custom checkers and rng (AC26, AC27)
    def test_topo_accepts_alternate_valid_and_rejects_invalid(self):
        a = run("fxb-custom", bad("fxb-custom", "alt_valid.py"), "submit", base_seed=SEED, count=40)
        self.assertEqual(a["status"], "accepted", a.get("cases", [])[-1:])
        b = run("fxb-custom", bad("fxb-custom", "invalid_order.py"), "submit", base_seed=SEED, count=40)
        self.assertEqual(b["status"], "wrong_answer")
        self.assertIn("violated", b["cases"][-1]["reason"])

    def test_reservoir_verdict_stable_over_10_submits(self):
        alt = HEADER + ("def sample_k(stream, k, rng):\n    return rng.sample(stream, min(k, len(stream)))\n")
        verdicts = {(r["status"], r["passed"]) for r in
                    (run("fxb-rng", alt, "submit", base_seed=SEED, count=20) for _ in range(10))}
        self.assertEqual(verdicts, {("accepted", 22)})

    def test_rset_constructor_rng_and_stability(self):
        code = HEADER + (
            "import random\n"
            "class RandomizedSet:\n"
            "    def __init__(self, *, rng):\n"
            "        assert isinstance(rng, random.Random)\n"
            "        self.rng, self.s = rng, []\n"
            "    def insert(self, val):\n"
            "        if val in self.s: return False\n"
            "        self.s.append(val); return True\n"
            "    def remove(self, val):\n"
            "        if val not in self.s: return False\n"
            "        self.s.remove(val); return True\n"
            "    def get_random(self):\n"
            "        return self.rng.choice(self.s)\n")
        results = [run("fxb-rset", code, "submit", base_seed=SEED, count=15) for _ in range(10)]
        self.assertEqual({(r["status"], r["passed"]) for r in results}, {("accepted", 17)})

    # ---- internal errors (never blamed on the user)
    def test_broken_reference_is_internal_error(self):
        d = write_temp_drill(self.tmp / "brokenref", fn_spec("fxa-brokenref", ["n"], samples=[
            {"input": {"n": 1}, "output": 1}, {"input": {"n": 2}, "output": 2}]),
            {"reference.py": "def f(n):\n    raise RuntimeError('reference bug')\n",
             "gen.py": "def gen(rng, size):\n    return {'n': size}\n"})
        r = run_drill(make_drill(d), "main", "template", "def f(n):\n    return n\n", "run", limiter=None)
        self.assertEqual(r["status"], "internal_error")
        self.assertEqual(r["internal_stage"], "reference")
        self.assertIn("reference bug", r["error"])

    def test_custom_case_reference_loop_is_invalid_testcase(self):
        d = write_temp_drill(self.tmp / "refloop", fn_spec("fxa-refloop", ["n"], timeout_s=2, samples=[
            {"input": {"n": 1}, "output": 1}, {"input": {"n": 2}, "output": 2}]),
            {"reference.py": "def f(n):\n    while n < 0:\n        pass\n    return n\n",
             "gen.py": "def gen(rng, size):\n    return {'n': size}\n"})
        r = run_drill(make_drill(d), "main", "template", "def f(n):\n    return n\n", "run",
                      cases=[{"n": 3}, {"n": -1}], limiter=None)
        self.assertEqual(r["status"], "invalid_testcase")
        self.assertEqual(r["timeout_case"]["index"], 1)

    def test_custom_case_reference_raise_is_invalid_testcase(self):
        d = write_temp_drill(self.tmp / "refraise", fn_spec("fxa-refraise", ["n"], samples=[
            {"input": {"n": 1}, "output": 1}, {"input": {"n": 2}, "output": 2}]),
            {"reference.py": "def f(n):\n    if n < 0:\n        raise ValueError('n must be >= 0')\n    return n\n",
             "gen.py": "def gen(rng, size):\n    return {'n': size}\n"})
        r = run_drill(make_drill(d), "main", "template", "def f(n):\n    return n\n", "run",
                      cases=[{"n": -5}, {"n": 4}], limiter=None)
        self.assertEqual(r["status"], "invalid_testcase")
        self.assertEqual(r["cases"][0]["status"], "invalid_testcase")
        self.assertEqual(r["cases"][1]["status"], "passed")

    # ---- output structures
    def _list_drill(self):
        return make_drill(write_temp_drill(self.tmp / "lst", fn_spec(
            "fxa-mklist", ["values"], return_type="list", max_size=20000, samples=[
                {"input": {"values": [1, 2]}, "output": [1, 2]}, {"input": {"values": []}, "output": []}]),
            {"reference.py": "from core.structures import to_linked\ndef f(values):\n    return to_linked(values)\n",
             "gen.py": "def gen(rng, size):\n    return {'values': list(range(size))}\n"}))

    def test_cyclic_list_output_is_wrong_answer(self):
        code = bad("fxb-cycle", "cyclic_list.py") + "\n\ndef f(values):\n    return build(values)\n"
        r = run_drill(self._list_drill(), "main", "template", code, "run", limiter=None)
        self.assertEqual(r["status"], "wrong_answer")
        self.assertEqual(r["cases"][0]["got"], {"__invalid_structure__": "list has a cycle"})
        self.assertEqual(r["cases"][0]["reason"], "list has a cycle")

    def test_long_list_compared_in_full(self):
        code = ("from core.structures import to_linked\n"
                "def f(values):\n    v = list(values)\n    if len(v) > 12000: v[12000] = -1\n    return to_linked(v)\n")
        r = run_drill(self._list_drill(), "main", "template", code, "run",
                      cases=[{"values": list(range(15000))}], limiter=None)
        self.assertEqual(r["status"], "wrong_answer")

    def test_shared_child_tree_is_wrong_answer_fast(self):
        d = make_drill(write_temp_drill(self.tmp / "tree", fn_spec(
            "fxa-mktree", ["values"], return_type="tree", samples=[
                {"input": {"values": [1, 2, 3]}, "output": [1, 2, 3]}, {"input": {"values": []}, "output": []}]),
            {"reference.py": "from core.structures import to_tree\ndef f(values):\n    return to_tree(values)\n",
             "gen.py": "def gen(rng, size):\n    return {'values': list(range(1, size + 1))}\n"}))
        code = ("from core.structures import TreeNode\n"
                "def f(values):\n    c = TreeNode(2)\n    return TreeNode(1, c, c)\n")
        t0 = time.time()
        r = run_drill(d, "main", "template", code, "run", limiter=None)
        self.assertLess(time.time() - t0, 2.5)
        self.assertEqual(r["cases"][0]["status"], "wrong_answer")
        self.assertEqual(r["cases"][0]["got"], {"__invalid_structure__": "tree has a cycle or shared node"})

    def test_hash_order_identical_across_processes(self):
        d = make_drill(write_temp_drill(self.tmp / "hash", fn_spec(
            "fxa-hashorder", ["xs"], samples=[
                {"input": {"xs": ["a"]}, "output": 1}, {"input": {"xs": []}, "output": 0}]),
            {"reference.py": "def f(xs):\n    return len(xs)\n",
             "gen.py": "def gen(rng, size):\n    return {'xs': list({'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'})}\n"}))
        wrong = "def f(xs):\n    return -1\n"
        a = run_drill(d, "main", "template", wrong, "submit", base_seed=7, count=5, limiter=None)
        b = run_drill(d, "main", "template", wrong, "submit", base_seed=7, count=5, limiter=None)
        self.assertEqual(a["cases"][0]["input"], b["cases"][0]["input"])


if __name__ == "__main__":
    unittest.main()
