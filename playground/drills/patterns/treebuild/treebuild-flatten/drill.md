# Flatten a tree to a preorder linked list

**Medium** · Construct / serialize tree — rewire in place using the left subtree's rightmost node

## Goal
Flatten the tree in place into a "linked list" that uses `right` pointers, in preorder, with every `left` set to `None`.
Practise the O(1)-space rewiring trick (Morris-style): splice each left subtree between a node and its right child.

## Contract
`flatten(root: Optional[TreeNode]) -> None`
- Modify the tree in place; the return value is ignored. The tree is compared afterwards in level order.
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree. A flattened tree looks like `[1,null,2,null,3]`.

## Edge cases
- Empty tree stays `[]`.
- A single node stays `[x]`.
- A tree with no left children is already flat.

## Examples
`root = [1,2,5,3,4,null,6]` → `[1,null,2,null,3,null,4,null,5,null,6]`.
`root = [0]` → `[0]`.

## Constraints
- `0 <= number of nodes <= 3000`
- `-100 <= node.val <= 100`

## Target complexity
Time O(n), space O(1).
