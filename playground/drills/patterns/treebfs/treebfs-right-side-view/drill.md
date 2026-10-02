# Binary tree right side view

**Medium** · Tree BFS / level order — level-by-level queue, keep the last node of each level

## Goal
Return the values visible when looking at the tree from the right side, top to bottom.
Practise the level-sized BFS loop (`for _ in range(len(q))`) that lets you act on the first or last node of every level.

## Contract
`right_side_view(root: Optional[TreeNode]) -> List[int]`
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.

## Edge cases
- Empty tree returns `[]`.
- A left-only chain is fully visible from the right.

## Examples
`root = [1,2,3,null,5,null,4]` → `[1,3,4]`.
`root = [1,2]` → `[1,2]` (2 is visible because level 2 has nothing to its right).

## Constraints
- `0 <= number of nodes <= 3000`
- `-100 <= node.val <= 100`

## Target complexity
Time O(n), space O(w).
