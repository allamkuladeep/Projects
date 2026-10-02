# Recover a BST with two swapped values

**Medium** · BST properties & inorder — inorder walk that spots the out-of-order pair

## Goal
Exactly two node values of a BST were swapped by mistake. Fix the tree in place without changing its shape.
Practise using "inorder is sorted" as a detector: watch `prev` and `cur` during an iterative inorder walk.

## Contract
`recover_tree(root: TreeNode) -> None`
- Modify node values in place; the return value is ignored. The tree is compared afterwards in level order.
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.
- Values are distinct, and exactly two of them are swapped.

## Edge cases
- The two swapped nodes are adjacent in inorder (only one drop).
- The root is one of the swapped nodes.
- A two-node tree.

## Examples
`root = [1,3,null,null,2]` → `[3,1,null,null,2]` (1 and 3 were swapped).
`root = [3,1,4,null,null,2]` → `[2,1,4,null,null,3]`.

## Constraints
- `2 <= number of nodes <= 3000`
- `-10^5 <= node.val <= 10^5`, distinct

## Target complexity
Time O(n), space O(h).
