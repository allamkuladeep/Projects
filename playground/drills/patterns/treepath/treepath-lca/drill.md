# Lowest common ancestor of a binary tree

**Medium** · Root-to-leaf paths & LCA — post-order search that bubbles found nodes upward

## Goal
Given two values `p` and `q` that both occur in the tree, return the value of their lowest common ancestor (a node is its own ancestor).
Practise the recursive LCA template: each call returns "the p/q node found in my subtree" or `None`.

## Contract
`lowest_common_ancestor(root: TreeNode, p: int, q: int) -> int`
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.
- All values are distinct; `p != q` and both are in the tree. Return the LCA's value.

## Edge cases
- One of `p`, `q` is an ancestor of the other: the answer is that ancestor.
- `p` or `q` may be the root.

## Examples
`root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1` → `3`.
`root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4` → `5` (5 is an ancestor of 4).

## Constraints
- `2 <= number of nodes <= 3000`
- `0 <= node.val <= 30000`, all distinct

## Target complexity
Time O(n), space O(h).
