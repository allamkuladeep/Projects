# Iterative preorder with an explicit stack

**Medium** · Binary tree traversals — pop, visit, push right then left

## Goal
Return the preorder (node, left, right) value sequence without recursion.
The twist: a stack is LIFO, so push the right child first and the left child second; the left subtree is then fully handled before the right one.

## Contract
`preorder_iterative(root: Optional[TreeNode]) -> List[int]`

- Trees use the LeetCode level-order wire format with `null` for missing children.

## Edge cases
- Empty tree returns `[]`.
- Single node.
- Skewed trees up to 1500 deep.
- Duplicate and negative values.

## Examples
`root = [1, null, 2, 3]` → `[1, 2, 3]`.

`root = []` → `[]`.

`root = [4, 2, 6, 1, 3, 5, 7]` → `[4, 2, 1, 3, 6, 5, 7]`.

## Constraints
- `0 <= number of nodes <= 1500`
- `-1000 <= node.val <= 1000`

## Target complexity
Time O(n), space O(h).
