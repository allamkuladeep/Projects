# House robber on a binary tree

**Medium** · Tree DP / rerooting — post-order returns a (take, skip) pair per subtree

## Goal
Each tree node is a house with `val` cash. Robbing two directly linked houses (parent and child) is not allowed. Return the largest total.
Practise tree DP: every subtree reports its best value with the root taken and with it skipped, and the parent combines them.

## Contract
`rob_tree(root: Optional[TreeNode]) -> int`

- Tree input uses LeetCode level order with `null` for missing children, e.g. `[3, 2, 3, null, 3, null, 1]`.
- Return the maximum sum over node sets with no parent-child pair.

## Edge cases
- Empty tree returns `0`.
- A single node returns its value.
- A long path-shaped tree (thousands of levels deep).

## Examples
`root = [3, 2, 3, null, 3, null, 1]` → `7` (the root `3`, plus the grandchildren `3` and `1`).

`root = [3, 4, 5, 1, 3, null, 1]` → `9` (`4 + 5`).

## Constraints
- `0 <= number of nodes <= 2000`
- `0 <= node.val <= 10^4`

## Target complexity
Time O(n), space O(h) where h is the tree height.
