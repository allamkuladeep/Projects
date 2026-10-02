# Single rotations: rotate left and rotate right

**Medium** · AVL tree — the three-pointer rotation every self-balancing BST is built from

## Goal
Apply one rotation at the root of a BST and return the new root.
Practise the rotation itself, so that AVL (and red-black) rebalancing becomes "pick the case, call the helper".

## Contract
`rotate(root: TreeNode, direction: str) -> TreeNode`

- `direction` is `"left"` or `"right"`.
- `"left"`: the root's right child becomes the new root. The generator guarantees `root.right` exists.
- `"right"`: the root's left child becomes the new root. The generator guarantees `root.left` exists.
- The in-order sequence must be unchanged; only the shape changes. Trees use the LeetCode level-order wire format.

## Edge cases
- The child being promoted has no inner subtree (`y.left` is `None` for a left rotation).
- The child being promoted has a large inner subtree that must move across.
- Two-node trees.

## Examples
`root = [2, 1, 4, null, null, 3, 5], direction = "left"` → `[4, 2, 5, 1, 3]`.
4 moves up, 2 becomes its left child, and 4's old left subtree (3) becomes 2's right child.

`root = [3, 2, null, 1], direction = "right"` → `[2, 1, 3]`.

## Constraints
- `2 <= number of nodes <= 2000`, keys distinct
- `-10^6 <= node.val <= 10^6`

## Target complexity
Time O(1), space O(1).
