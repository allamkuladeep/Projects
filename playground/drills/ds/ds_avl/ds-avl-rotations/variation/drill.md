# Double rotations: left-right and right-left

**Medium** · AVL tree — two single rotations fix a zig-zag imbalance

## Goal
Apply a double rotation at the root and return the new root.
The twist: when the heavy child leans the other way (a zig-zag), one rotation isn't enough. Rotate the child first to straighten the zig-zag, then rotate the root.

## Contract
`rotate_double(root: TreeNode, direction: str) -> TreeNode`

- `"left_right"`: rotate `root.left` left, then rotate `root` right. The generator guarantees `root.left.right` exists.
- `"right_left"`: rotate `root.right` right, then rotate `root` left. The generator guarantees `root.right.left` exists.
- In both cases the grandchild ends up as the new root. Trees use the LeetCode level-order wire format.

## Edge cases
- Minimal three-node zig-zags.
- The grandchild has its own subtrees, which split between the two sides.
- Large subtrees hanging off the nodes that don't move.

## Examples
`root = [5, 2, null, 1, 3], direction = "left_right"` → `[3, 2, 5, 1]`.
Rotating 2 left gives `5 -> 3 -> 2 -> 1`; rotating 5 right puts 3 on top.

`root = [1, null, 4, 3, 5], direction = "right_left"` → `[3, 1, 4, null, null, null, 5]`.

## Constraints
- `3 <= number of nodes <= 2000`, keys distinct
- `-10^6 <= node.val <= 10^6`

## Target complexity
Time O(1), space O(1).
