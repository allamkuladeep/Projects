# Iterative inorder with an explicit stack

**Medium** · Binary tree traversals — simulate the call stack: push left spine, pop, go right

## Goal
Return the inorder (left, node, right) value sequence of a binary tree without recursion.
Practise the explicit-stack inorder template, the same loop that powers BST iterators and kth-smallest.

## Contract
`inorder_iterative(root: Optional[TreeNode]) -> List[int]`

- Trees use the LeetCode level-order wire format with `null` for missing children.
- Use a list as the stack; recursion is the thing being replaced.

## Edge cases
- Empty tree returns `[]`.
- Single node.
- Fully left- or right-skewed trees (depth up to 1500, deeper than a default recursion limit would like).
- Duplicate and negative values.

## Examples
`root = [1, null, 2, 3]` → `[1, 3, 2]`.

`root = []` → `[]`.

`root = [4, 2, 6, 1, 3, 5, 7]` → `[1, 2, 3, 4, 5, 6, 7]`.

## Constraints
- `0 <= number of nodes <= 1500`
- `-1000 <= node.val <= 1000`

## Target complexity
Time O(n), space O(h).
