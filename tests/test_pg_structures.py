import unittest

from core.structures import (CONVERT_IN, ListNode, TreeNode, to_linked, to_linked_cycle, to_list, to_list_safe,
                             to_tree, to_tree_list, to_tree_list_safe)


class SafeConverterTests(unittest.TestCase):
    def test_normal_values_match_existing(self):
        for vals in ([], [1], [1, 2, 3], list(range(500))):
            self.assertEqual(to_list_safe(to_linked(vals)), to_list(to_linked(vals)))
        for vals in ([], [1], [1, None, 2, 3], [5, 3, 8, 1, 4, None, 9], [1, 2, None, 3, None, 4]):
            self.assertEqual(to_tree_list_safe(to_tree(vals)), to_tree_list(to_tree(vals)))

    def test_long_list_is_complete(self):
        vals = list(range(15000))
        self.assertEqual(to_list_safe(to_linked(vals)), vals)        # to_list would stop at 10,000

    def test_list_cycle(self):
        head = to_linked_cycle({"values": [1, 2, 3], "pos": 0})
        self.assertEqual(to_list_safe(head), {"__invalid_structure__": "list has a cycle"})

    def test_list_over_cap(self):
        self.assertEqual(to_list_safe(to_linked([1, 2, 3, 4]), cap=3), {"__invalid_structure__": "list over 3 nodes"})

    def test_list_non_node(self):
        head = ListNode(1, "nope")
        self.assertEqual(to_list_safe(head), {"__invalid_structure__": "non-node object in list: str"})

    def test_tree_shared_node_and_cycle(self):
        shared = TreeNode(2)
        root = TreeNode(1, shared, shared)
        self.assertEqual(to_tree_list_safe(root), {"__invalid_structure__": "tree has a cycle or shared node"})
        root2 = TreeNode(1)
        root2.left = root2
        self.assertEqual(to_tree_list_safe(root2), {"__invalid_structure__": "tree has a cycle or shared node"})

    def test_tree_over_cap(self):
        self.assertEqual(to_tree_list_safe(to_tree([1, 2, 3, 4]), cap=3), {"__invalid_structure__": "tree over 3 nodes"})

    def test_tree_non_node(self):
        root = TreeNode(1, 5, None)
        self.assertEqual(to_tree_list_safe(root), {"__invalid_structure__": "non-node object in tree: int"})

    def test_cycle_list_conversion(self):
        self.assertIs(CONVERT_IN["cycle_list"], to_linked_cycle)
        head = to_linked_cycle({"values": [3, 2, 0, -4], "pos": 1})
        tail = head.next.next.next
        self.assertIs(tail.next, head.next)
        self.assertEqual(to_list(to_linked_cycle({"values": [1, 2], "pos": -1})), [1, 2])
        self.assertIsNone(to_linked_cycle({"values": [], "pos": -1}))

    def test_existing_converters_unchanged(self):
        self.assertEqual(to_list(to_linked(list(range(12000)))), list(range(10000)))
        self.assertEqual(to_tree_list(to_tree([1, None, 2])), [1, None, 2])


if __name__ == "__main__":
    unittest.main()
