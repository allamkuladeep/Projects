# Kth smallest key in a BST

**Medium** · Binary search tree — inorder is sorted; stop the iterative inorder at the k-th pop

## Goal
Return the k-th smallest key (1-indexed) of a BST.
Practise the early-exit iterative inorder: push the left spine, pop, count, go right, and stop at `k`.

## Contract
`kth_smallest(root: Optional[TreeNode], k: int) -> int`

- `1 <= k <= number of nodes`, keys are distinct.
- Trees use the LeetCode level-order wire format with `null` for missing children.

## Edge cases
- `k = 1` (the minimum) and `k = n` (the maximum).
- Single-node tree.
- Skewed chains up to 300 deep.
- Negative keys.

## Examples
`root = [5, 3, 6, 2, 4, null, null, 1], k = 3` → `3` (sorted keys are 1, 2, 3, 4, 5, 6).

`root = [1], k = 1` → `1`.

## Constraints
- `1 <= number of nodes <= 2000`, keys distinct
- `-10^6 <= node.val <= 10^6`

## Target complexity
Time O(h + k), space O(h).
