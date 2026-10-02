# Diameter of a binary tree

**Easy** · Tree DFS (recursive, bottom-up) — return height up the recursion, update a global best on the way

## Goal
Return the number of edges on the longest path between any two nodes of a binary tree.
Practise the bottom-up DFS template: each call returns one value to its parent (the height) while updating a second answer (the best path) on the side.

## Contract
`diameter(root: Optional[TreeNode]) -> int`
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.
- The path does not have to pass through the root.

## Edge cases
- Empty tree returns `0`.
- A single node returns `0`.
- A chain of `n` nodes returns `n - 1`.

## Examples
`root = [1,2,3,4,5]` → `3` (the path `4 → 2 → 1 → 3` or `5 → 2 → 1 → 3`).
`root = []` → `0`.

## Constraints
- `0 <= number of nodes <= 3000`
- `-100 <= node.val <= 100`

## Target complexity
Time O(n), space O(h).
