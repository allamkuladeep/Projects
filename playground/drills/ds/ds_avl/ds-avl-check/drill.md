# Check the AVL invariant and report the height

**Medium** · AVL tree — one post-order pass computes heights, balance factors and BST bounds together

## Goal
Decide whether a binary tree is a valid AVL tree, and if it is, return its height.
Practise the height/balance bookkeeping that AVL insertion maintains, as a single bottom-up pass with an early `-1` failure signal.

## Contract
`avl_height(root: Optional[TreeNode]) -> int`

- A valid AVL tree is a strict BST (no equal keys) in which every node satisfies `|height(left) - height(right)| <= 1`.
- Return the height when valid (empty tree `0`, single node `1`), otherwise `-1`.
- Trees use the LeetCode level-order wire format with `null` for missing children.

## Edge cases
- Empty tree returns `0`.
- A valid BST that is unbalanced somewhere deep (not only at the root).
- A perfectly balanced tree that breaks BST order (a value on the wrong side of an ancestor, or two swapped keys).
- Duplicate keys.

## Examples
`root = [2, 1, 3]` → `2`.

`root = []` → `0`.

`root = [1, null, 2, null, 3]` → `-1`: a BST, but node 1 has balance `0 - 2 = -2`.

`root = [5, 3, 8, 1, 6]` → `-1`: heights are fine, but 6 is in the left subtree of 5.

## Constraints
- `0 <= number of nodes <= 2002`
- `-10^6 <= node.val <= 10^6 + 2`

## Target complexity
Time O(n), space O(h).
