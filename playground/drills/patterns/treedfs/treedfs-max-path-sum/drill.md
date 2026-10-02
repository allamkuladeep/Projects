# Binary tree maximum path sum

**Hard** · Tree DFS (recursive, bottom-up) — return the best one-sided gain, record the best two-sided path

## Goal
Return the maximum sum of any non-empty path in the tree (a path is a sequence of nodes joined by edges, each node used at most once).
This is the hardest form of the bottom-up template: negative gains are clipped to 0 before they are combined.

## Contract
`max_path_sum(root: TreeNode) -> int`
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.
- The tree has at least one node.

## Edge cases
- A single node returns its value, even when negative.
- All values negative: the answer is the largest single value.

## Examples
`root = [1,2,3]` → `6` (the path `2 → 1 → 3`).
`root = [-10,9,20,null,null,15,7]` → `42` (the path `15 → 20 → 7`).

## Constraints
- `1 <= number of nodes <= 3000`
- `-1000 <= node.val <= 1000`

## Target complexity
Time O(n), space O(h).
