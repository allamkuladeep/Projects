# Height-balanced check

**Easy** · Tree DFS (recursive, bottom-up) — bottom-up heights with a -1 sentinel for early exit

## Goal
Decide whether a binary tree is height-balanced: at every node the heights of the two subtrees differ by at most 1.
Practise returning a combined value up the recursion (height, or -1 meaning "unbalanced below") instead of calling a separate height function per node.

## Contract
`is_balanced(root: Optional[TreeNode]) -> bool`
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.

## Edge cases
- Empty tree returns `True`.
- A single node returns `True`.
- A tree can be unbalanced deep inside even when the root's two heights are equal.

## Examples
`root = [3,9,20,null,null,15,7]` → `True`.
`root = [1,2,2,3,3,null,null,4,4]` → `False` (the left subtree has height 3, the right has height 1).

## Constraints
- `0 <= number of nodes <= 3000`
- `-100 <= node.val <= 100`

## Target complexity
Time O(n), space O(h).
