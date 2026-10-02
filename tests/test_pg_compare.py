import types
import unittest

from core.structures import ListNode, TreeNode, to_linked, to_tree
from playground.driver import CheckerError, RefOutputError, compare_case, to_json_value


def fn(mode, **kw):
    return {"kind": "function", "compare": mode, **kw}


def cls(mode):
    return {"kind": "class", "compare": mode}


def checker(f):
    return types.SimpleNamespace(check=f)


class CompareTests(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(compare_case(fn("exact"), {}, [1, 2], [1, 2]), (True, None, None))
        self.assertFalse(compare_case(fn("exact"), {}, [2, 1], [1, 2])[0])
        self.assertTrue(compare_case(fn("exact"), {}, 2.0, 2)[0])        # documented leniency (harness ==)
        self.assertTrue(compare_case(fn("exact"), {}, 1, True)[0])

    def test_unordered(self):
        self.assertTrue(compare_case(fn("unordered"), {}, [3, 1, 2], [1, 2, 3])[0])
        self.assertFalse(compare_case(fn("unordered"), {}, [[2, 1]], [[1, 2]])[0])
        self.assertFalse(compare_case(fn("unordered"), {}, [1, 1, 2], [1, 2, 2])[0])

    def test_unordered_deep(self):
        self.assertTrue(compare_case(fn("unordered_deep"), {}, [[2, 1], [3]], [[3], [1, 2]])[0])
        self.assertFalse(compare_case(fn("unordered_deep"), {}, [[2, 1]], [[1, 3]])[0])

    def test_float_modes(self):
        self.assertTrue(compare_case(fn("float", float_tol=1e-3), {}, 1.0004, 1.0)[0])
        self.assertFalse(compare_case(fn("float", float_tol=1e-6), {}, 1.01, 1.0)[0])
        self.assertTrue(compare_case(fn("float_list", float_tol=1e-6), {}, [1.0, 2.0000001], [1, 2])[0])
        self.assertFalse(compare_case(fn("float_list"), {}, [1.0], [1.0, 2.0])[0])
        self.assertFalse(compare_case(fn("float"), {}, "abc", 1.0)[0])

    def test_markers_never_equal(self):
        self.assertFalse(compare_case(fn("exact"), {}, {"__invalid_structure__": "list has a cycle"}, [1])[0])

    def test_class_per_op(self):
        ok, k, _ = compare_case(cls("exact"), {}, [None, 1, 2, 3], [None, 1, 5, 3])
        self.assertEqual((ok, k), (False, 2))
        self.assertEqual(compare_case(cls("exact"), {}, [None, 1], [None, 1]), (True, None, None))

    def test_class_length_mismatch(self):
        ok, k, reason = compare_case(cls("exact"), {}, [None, 1], [None, 1, 2])
        self.assertEqual((ok, k), (False, 2))
        self.assertIn("2 op outputs", reason)

    def test_class_unordered_per_op(self):
        self.assertTrue(compare_case(cls("unordered"), {}, [None, ["b", "a"]], [None, ["a", "b"]])[0])

    def test_custom(self):
        self.assertEqual(compare_case(fn("custom"), {}, 1, 1, checker(lambda i, g, e: True)), (True, None, None))
        self.assertEqual(compare_case(fn("custom"), {}, 1, 1, checker(lambda i, g, e: False)), (False, None, None))
        self.assertEqual(compare_case(fn("custom"), {}, 1, 1, checker(lambda i, g, e: "bad edge")),
                         (False, None, "bad edge"))

    def test_custom_class_op_reason(self):
        ok, k, reason = compare_case(cls("custom"), {}, [], [], checker(lambda i, g, e: "op 7: wrong"))
        self.assertEqual((ok, k, reason), (False, 7, "op 7: wrong"))

    def test_custom_gets_fresh_input(self):
        inp = {"a": [1, 2]}

        def mutate(i, g, e):
            i["a"].append(3)
            return True
        compare_case(fn("custom"), inp, 1, 1, checker(mutate))
        self.assertEqual(inp, {"a": [1, 2]})

    def test_custom_exception_and_bad_return_are_internal(self):
        def boom(i, g, e):
            raise TypeError("x")
        with self.assertRaises(CheckerError):
            compare_case(fn("custom"), {}, 1, 1, checker(boom))
        with self.assertRaises(CheckerError):
            compare_case(fn("custom"), {}, 1, 1, checker(lambda i, g, e: 1))
        with self.assertRaises(CheckerError):
            compare_case(fn("custom"), {}, 1, 1, checker(lambda i, g, e: None))


class ToJsonValueTests(unittest.TestCase):
    def test_nodes_and_norm(self):
        self.assertEqual(to_json_value(to_linked([1, 2]), "user"), [1, 2])
        self.assertEqual(to_json_value(to_tree([1, None, 2]), "user"), [1, None, 2])
        self.assertEqual(to_json_value((1, {3, 2}), "user"), [1, [2, 3]])
        self.assertEqual(to_json_value({1: "a"}, "user"), {"1": "a"})

    def test_typed(self):
        self.assertEqual(to_json_value(to_linked([4]), "user", "list"), [4])
        self.assertEqual(to_json_value(None, "user", "tree"), [])

    def test_unserializable_user_vs_reference(self):
        v = to_json_value(object(), "user")
        self.assertIn("__unserializable__", v)
        self.assertIn("TypeError", v["__unserializable__"])
        self.assertIn("__unserializable__", to_json_value(float("nan"), "user"))
        with self.assertRaises(RefOutputError):
            to_json_value(object(), "reference")

    def test_deep_nesting_is_caught(self):
        x = []
        for _ in range(100000):
            x = [x]
        v = to_json_value(x, "user")
        self.assertIn("__unserializable__", v)

    def test_cycle_marker(self):
        head = ListNode(1)
        head.next = head
        self.assertEqual(to_json_value(head, "user"), {"__invalid_structure__": "list has a cycle"})
        t = TreeNode(1)
        t.left = t
        self.assertEqual(to_json_value(t, "user"), {"__invalid_structure__": "tree has a cycle or shared node"})


if __name__ == "__main__":
    unittest.main()
