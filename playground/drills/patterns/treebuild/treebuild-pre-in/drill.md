# Build a tree from preorder and inorder

**Medium** · Construct / serialize tree — root from preorder, split by an inorder index map

## Goal
Rebuild a binary tree from its preorder and inorder traversals (all values distinct).
Practise divide and conquer on index ranges with a value-to-index map, which keeps the build O(n).

## Contract
`build_tree(preorder: List[int], inorder: List[int]) -> Optional[TreeNode]`
- Both lists describe the same tree with distinct values. Return the root.
- The result is compared in level order: Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.

## Edge cases
- Empty lists return `None` (`[]`).
- A chain (every node has only a left child, or only a right child).

## Examples
`preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]` → `[3,9,20,null,null,15,7]`.
`preorder = [-1], inorder = [-1]` → `[-1]`.

## Constraints
- `0 <= n <= 3000`
- `-10^5 <= values <= 10^5`, distinct

## Target complexity
Time O(n), space O(n).
