# Build a tree from inorder and postorder

**Medium** · Construct / serialize tree — root from the end of postorder, right subtree first

## Goal
Rebuild a binary tree from its inorder and postorder traversals (distinct values).
Same index-map template, mirrored: the root is the last postorder value, and the right subtree is built first.

## Contract
`build_tree_post(inorder: List[int], postorder: List[int]) -> Optional[TreeNode]`
- The result is compared in level order: Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.

## Edge cases
- Empty lists return `[]`.
- Chains to either side.

## Examples
`inorder = [9,3,15,20,7], postorder = [9,15,7,20,3]` → `[3,9,20,null,null,15,7]`.
`inorder = [2,1], postorder = [2,1]` → `[1,2]`.

## Constraints
- `0 <= n <= 3000`
- `-10^5 <= values <= 10^5`, distinct

## Target complexity
Time O(n), space O(n).
