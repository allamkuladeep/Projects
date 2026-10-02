# Recursive preorder, inorder and postorder

**Easy** · Binary tree traversals — one recursive walk, three visit positions

## Goal
Return the preorder, inorder and postorder value sequences of a binary tree, using recursion.
Practise the depth-first template: the visit (append) goes before, between, or after the two recursive calls.

## Contract
`dfs_orders(root: Optional[TreeNode]) -> List[List[int]]`

- Return `[preorder, inorder, postorder]`, each a list of node values.
- Trees use the LeetCode level-order wire format with `null` for missing children: `[1, null, 2, 3]` is `1` with right child `2`, whose left child is `3`.

## Edge cases
- Empty tree (`[]`) returns `[[], [], []]`.
- Single node.
- Fully left- or right-skewed trees (depth up to 1200).
- Duplicate and negative values.

## Examples
`root = [1, null, 2, 3]` → `[[1, 2, 3], [1, 3, 2], [3, 2, 1]]`.

`root = []` → `[[], [], []]`.

`root = [4, 2, 6, 1, 3, 5, 7]` → preorder `[4, 2, 1, 3, 6, 5, 7]`, inorder `[1, 2, 3, 4, 5, 6, 7]`, postorder `[1, 3, 2, 5, 7, 6, 4]`.

## Constraints
- `0 <= number of nodes <= 1200`
- `-1000 <= node.val <= 1000`
- Tree depth can reach the node count (skewed trees); the runner allows recursion that deep.

## Target complexity
Time O(n), space O(h) recursion.
