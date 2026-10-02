# BST delete: leaf, one child, two children

**Medium** · Binary search tree — splice out 0/1-child nodes; swap in the in-order successor for 2 children

## Goal
Delete `key` from a BST of distinct keys and return the (possibly new) root.
Practise the three delete cases, and the successor swap that reduces the hard case to an easy one.

## Contract
`delete_node(root: Optional[TreeNode], key: int) -> Optional[TreeNode]`

- If `key` is absent, return the tree unchanged.
- Leaf: remove it. One child: the child takes the node's place.
- Two children: the node takes the key of its **in-order successor** (the leftmost node of its right subtree), and that successor is removed from the right subtree. Use the successor, not the predecessor: the resulting shape is compared exactly.
- Trees use the LeetCode level-order wire format with `null` for missing children.

## Edge cases
- Empty tree.
- Missing key (smaller than all, larger than all, or between keys).
- Deleting the root in each of the three cases (the returned root changes for 0 or 1 child).
- The successor is the node's right child itself (it has no left child).
- Skewed chains up to 300 deep.

## Examples
`root = [5, 3, 6, 2, 4, null, 7], key = 3` → `[5, 4, 6, 2, null, null, 7]`. Node 3 has two children; its successor 4 moves up.

`root = [5, 3, 6, 2, 4, null, 7], key = 7` → `[5, 3, 6, 2, 4]` (leaf).

`root = [5, 3, 6, 2, 4, null, 7], key = 6` → `[5, 3, 7, 2, 4]` (one child).

## Constraints
- `0 <= number of nodes <= 2000`, keys distinct
- `-10^6 - 1 <= key, node.val <= 10^6 + 1`

## Target complexity
Time O(h), space O(1).
