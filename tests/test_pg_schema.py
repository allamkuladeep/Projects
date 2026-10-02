import copy
import json
import unittest

from core.paths import lp
from playground.catalog import GROUPS_FILE, PATTERNS_FILE, resolve_groups
from playground.schema import validate_spec

GDOC = json.loads(lp(GROUPS_FILE).read_text(encoding="utf-8"))
PATTERNS = json.loads(lp(PATTERNS_FILE).read_text(encoding="utf-8"))
GROUPS = resolve_groups(GDOC, PATTERNS)
COV = {c["id"] for c in GDOC["coverage"]}

FUNC = {
    "schema": 1, "id": "twoptr-count-pairs-below-target", "title": "Count pairs with sum below target (sorted array)",
    "track": "patterns", "group": "TWOPTR", "topic": "Two Pointers & Sliding Window", "pattern_ids": ["TWOPTR"],
    "covers": [], "order": 1, "difficulty": "Easy", "companies": ["google", "meta", "amazon"],
    "levels": ["skeleton", "template", "variation"],
    "hints": ["If nums[l] + nums[r] < target, every index between l and r also pairs with l."],
    "complexity": {"time": "O(n)", "space": "O(1)"},
    "kind": "function", "entry": "count_pairs_below", "params": ["nums", "target"], "compare": "exact",
    "samples": [{"input": {"nums": [-1, 1, 2, 3, 5], "target": 4}, "output": 4},
                {"input": {"nums": [], "target": 0}, "output": 0}],
    "min_size": 0, "max_size": 50000,
    "variation": {
        "title": "Count pairs with sum in [lo, hi]", "hints": ["count(<= hi) - count(<= lo - 1)."],
        "complexity": {"time": "O(n)", "space": "O(1)"}, "covers": [],
        "kind": "function", "entry": "count_pairs_in_range", "params": ["nums", "lo", "hi"], "compare": "exact",
        "samples": [{"input": {"nums": [1, 2, 3, 4], "lo": 4, "hi": 5}, "output": 3},
                    {"input": {"nums": [5], "lo": 0, "hi": 10}, "output": 0}],
        "max_size": 50000},
}

CLASS = {
    "schema": 1, "id": "ds-stack-min-stack", "title": "Min stack", "track": "ds", "group": "DS_STACK",
    "topic": "Linear Structures", "pattern_ids": ["STACK"], "covers": ["stack.min_stack"], "order": 3,
    "difficulty": "Easy", "companies": ["amazon"], "levels": ["skeleton", "template"], "hints": ["aux stack"],
    "complexity": {"time": "O(1)", "space": "O(n)"},
    "kind": "class", "entry": "MinStack", "methods": ["push", "pop", "top", "get_min", "size"], "compare": "exact",
    "samples": [
        {"input": {"ops": ["MinStack", "push", "push", "get_min", "pop", "get_min", "pop", "pop"],
                   "args": [[], [3], [1], [], [], [], [], []]}, "output": [None, None, None, 1, 1, 3, 3, None]},
        {"input": {"ops": ["MinStack", "pop"], "args": [[], []]}, "output": [None, None]}],
    "max_size": 2000,
}

CHK = {"main": False, "variation": False}


def errs(spec, chk=CHK, orders=None):
    return validate_spec(spec, groups=GROUPS, patterns=PATTERNS, coverage_ids=COV, contract_dir_has_checker=chk,
                         orders_seen=orders)


class SchemaTests(unittest.TestCase):
    def assertFails(self, spec, needle, chk=CHK):
        e = errs(spec, chk)
        self.assertTrue(e, f"expected an error containing {needle!r}")
        self.assertTrue(any(needle in x for x in e), e)

    def mut(self, base, fn):
        s = copy.deepcopy(base)
        fn(s)
        return s

    def test_examples_valid(self):
        self.assertEqual(errs(FUNC), [])
        self.assertEqual(errs(CLASS), [])

    # ---- top-level fields
    def test_top_level_rules(self):
        cases = [
            (lambda s: s.pop("title"), "missing required field 'title'"),
            (lambda s: s.update(schema=2), "schema must be 1"),
            (lambda s: s.update(schema=True), "schema must be 1"),
            (lambda s: s.update(id="TwoPtr-x"), "id must match"),
            (lambda s: s.update(id="hash-wrong-prefix"), "id must start with 'twoptr-'"),
            (lambda s: s.update(id="twoptr-" + "a" * 50), "id must match"),
            (lambda s: s.update(title=""), "title must be 1..80"),
            (lambda s: s.update(track="ds"), "does not match group track"),
            (lambda s: s.update(group="NOPE"), "unknown group"),
            (lambda s: s.pop("topic"), "missing required field 'topic'"),
            (lambda s: s.update(topic="Arrays & Hashing"), "topic must equal"),
            (lambda s: s.update(pattern_ids=["NOPE_ID"]), "unknown pattern id"),
            (lambda s: s.update(pattern_ids=["HASH", "TWOPTR"]), "pattern_ids[0] must equal group"),
            (lambda s: s.update(pattern_ids=[]), "pattern_ids must be 1..4"),
            (lambda s: s.update(covers=["no.such"]), "unknown coverage id"),
            (lambda s: s.update(order=0), "order must be"),
            (lambda s: s.update(order=True), "order must be"),
            (lambda s: s.update(difficulty="easy"), "difficulty"),
            (lambda s: s.update(companies=["netflix"]), "companies"),
            (lambda s: s.update(companies=[]), "companies"),
            (lambda s: s.update(levels=["template"]), "levels must contain"),
            (lambda s: s.update(levels=["skeleton", "template"]), "requires the variation object"),
            (lambda s: s.update(hints=[]), "hints"),
            (lambda s: s.update(hints=["x" * 401]), "hints"),
            (lambda s: s.update(complexity={"time": "O(n)"}), "complexity"),
            (lambda s: s.update(random_cases=100), "unknown key 'random_cases'"),
            (lambda s: s.update(colour="red"), "unknown key 'colour'"),
        ]
        for fn, needle in cases:
            with self.subTest(needle=needle):
                self.assertFails(self.mut(FUNC, fn), needle)

    def test_track_a_topic_from_groups_json(self):
        self.assertFails(self.mut(CLASS, lambda s: s.update(topic="Stack & Queue")), "topic must equal")

    def test_order_uniqueness(self):
        orders = set()
        self.assertEqual(errs(FUNC, orders=orders), [])
        e = errs(self.mut(FUNC, lambda s: s.update(id="twoptr-other")), orders=orders)
        self.assertTrue(any("order 1 already used" in x for x in e), e)

    # ---- function contract cross-field rules (§3.2.1)
    def test_function_rules(self):
        cases = [
            (lambda s: s.pop("params"), "requires 'params'"),
            (lambda s: s.update(params=["nums", "nums"]), "params must be"),
            (lambda s: s.update(params=["class"]), "params must be"),
            (lambda s: s.update(methods=["x"]), "must not have 'methods'"),
            (lambda s: s.update(arg_types={"other": "list"}), "not in params"),
            (lambda s: s.update(arg_types={"nums": "array"}), "arg_types['nums']"),
            (lambda s: s.update(output_from="arg:zzz"), "not in params"),
            (lambda s: s.update(output_from="sideways"), "output_from must be"),
            (lambda s: s.update(arg_types={"nums": "cycle_list"}, output_from="arg:nums"), "cycle_list"),
            (lambda s: s.update(output_from="arg:nums", return_type="list"), "return_type must be null"),
            (lambda s: s.update(return_type="node_index"), "node_index"),
            (lambda s: s.update(return_type="cycle_list"), "return_type must be null or one of"),
            (lambda s: s.update(arg_types={"nums": "list"}, return_type="node_index", output_from="arg:nums"),
             "requires output_from 'return'"),
            (lambda s: s.update(rng_param="nums"), "rng_param must not be one of params"),
            (lambda s: s.update(rng_param="count_pairs_below"), "rng_param must differ from entry"),
            (lambda s: s.update(rng_param="for"), "rng_param must be an identifier"),
            (lambda s: s.update(compare="any_of"), "compare must be one of"),
            (lambda s: s.update(float_tol=1e-6), "float_tol is only allowed"),
            (lambda s: s.update(compare="float", float_tol=0.5), "float_tol must be"),
            (lambda s: s.update(min_size=60000), "min_size must be <= max_size"),
            (lambda s: s.update(max_size=200001), "max_size must be an int"),
            (lambda s: s.update(timeout_s=30), "timeout_s"),
            (lambda s: s.update(samples=s["samples"][:1]), "samples must be a list of 2..10"),
            (lambda s: s["samples"][0]["input"].pop("target"), "sample 1: input keys"),
            (lambda s: s["samples"][0].update(extra=1), "sample 1: must be"),
            (lambda s: s.update(entry="not valid"), "entry must be a Python identifier"),
        ]
        for fn, needle in cases:
            with self.subTest(needle=needle):
                self.assertFails(self.mut(FUNC, fn), needle)

    def test_valid_function_variants(self):
        ok = [
            lambda s: s.update(arg_types={"nums": "list"}, output_from="arg:nums"),
            lambda s: s.update(output_from="return+arg:nums"),
            lambda s: s.update(rng_param="rng"),
            lambda s: s.update(compare="float", float_tol=1e-4),
        ]
        for fn in ok:
            self.assertEqual(errs(self.mut(FUNC, fn)), [])
        node_idx = self.mut(FUNC, lambda s: s.update(arg_types={"nums": "cycle_list"}, return_type="node_index"))
        self.assertEqual(errs(node_idx), [])

    def test_custom_requires_checker(self):
        self.assertFails(self.mut(FUNC, lambda s: s.update(compare="custom")), "checker.py")
        self.assertFails(FUNC, "checker.py", chk={"main": True, "variation": False})
        self.assertEqual(errs(self.mut(FUNC, lambda s: s.update(compare="custom")), chk={"main": True, "variation": False}), [])

    # ---- class contract rules
    def test_class_rules(self):
        cases = [
            (lambda s: s.update(params=["x"]), "class contract must not have 'params'"),
            (lambda s: s.update(arg_types={}), "class contract must not have 'arg_types'"),
            (lambda s: s.update(return_type=None), "class contract must not have 'return_type'"),
            (lambda s: s.update(output_from="return"), "class contract must not have 'output_from'"),
            (lambda s: s.pop("methods"), "requires 'methods'"),
            (lambda s: s.update(methods=["MinStack", "push"]), "entry must not be one of methods"),
            (lambda s: s.update(rng_param="MinStack"), "rng_param must differ from entry"),
            (lambda s: s.update(rng_param="push"), "rng_param must not be one of methods"),
            (lambda s: s.update(max_size=2001), "max_size must be an int in 1..2000"),
            (lambda s: s["samples"][0]["input"]["ops"].__setitem__(0, "Other"), "ops[0] must be"),
            (lambda s: s["samples"][0]["input"]["ops"].__setitem__(1, "peek"), "not in methods"),
            (lambda s: s["samples"][0]["input"]["args"].pop(), "len(ops) must equal len(args)"),
        ]
        for fn, needle in cases:
            with self.subTest(needle=needle):
                self.assertFails(self.mut(CLASS, fn), needle)

    def test_class_rng_param_valid(self):
        self.assertEqual(errs(self.mut(CLASS, lambda s: s.update(rng_param="rng"))), [])

    # ---- variation
    def test_variation_rules(self):
        cases = [
            (lambda s: s["variation"].update(topic="x"), "variation: unknown key 'topic'"),
            (lambda s: s["variation"].pop("hints"), "variation: missing required field 'hints'"),
            (lambda s: s["variation"].pop("covers"), "variation: missing required field 'covers'"),
            (lambda s: s["variation"].update(covers=["nope.x"]), "variation: unknown coverage id"),
            (lambda s: s["variation"].update(rng_param="lo"), "variation: rng_param must not be one of params"),
            (lambda s: s["variation"].pop("max_size"), "variation: missing required field 'max_size'"),
        ]
        for fn, needle in cases:
            with self.subTest(needle=needle):
                self.assertFails(self.mut(FUNC, fn), needle)

    def test_bool_is_not_int(self):
        self.assertFails(self.mut(FUNC, lambda s: s.update(max_size=True)), "max_size")
        self.assertFails(self.mut(FUNC, lambda s: s.update(timeout_s=float("inf"))), "timeout_s")


if __name__ == "__main__":
    unittest.main()
