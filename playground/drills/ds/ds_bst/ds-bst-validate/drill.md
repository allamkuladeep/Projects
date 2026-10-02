# Validate a BST with min/max bounds

**Medium** · Binary search tree — pass an open interval down; every node must fall strictly inside it

## Goal
Return whether a binary tree is a valid BST: for every node, all keys in its left subtree are smaller and all keys in its right subtree are larger.
Practise the bounds technique (or, equivalently, checking that the inorder sequence is strictly increasing).

## Contract
`is_valid_bst(root: Optional[TreeNode]) -> bool`

- Strict ordering: equal keys anywhere make the tree invalid.
- Trees use the LeetCode level-order wire format with `null` for missing children.

## Edge cases
- Empty tree and single node are valid.
- A node that is fine relative to its parent but violates a grandparent or the root (for example a right child inside the left subtree that is larger than the root).
- A child equal to its parent.
- Two swapped keys in an otherwise valid BST.
- Skewed chains up to 300 deep.

## Examples
`root = [2, 1, 3]` → `True`.

`root = [5, 1, 4, null, null, 3, 6]` → `False`: 4 is the right child of 5 but smaller than it.

`root = [5, 4, 6, null, null, 3, 7]` → `False`: 3 is in the right subtree of 5.

`root = []` → `True`.

## Constraints
- `0 <= number of nodes <= 2000`
- `-10^6 - 3 <= node.val <= 10^6 + 3`

## Target complexity
Time O(n), space O(h).
