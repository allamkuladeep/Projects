# Zigzag level order

**Medium** · Tree BFS / level order — level loop with a direction flag

## Goal
Return the node values level by level, alternating left-to-right and right-to-left, starting left-to-right at the root.
Practise carrying per-level state (the direction) through the level-sized BFS loop.

## Contract
`zigzag_level_order(root: Optional[TreeNode]) -> List[List[int]]`
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.

## Edge cases
- Empty tree returns `[]`.
- A single node returns `[[val]]`.

## Examples
`root = [3,9,20,null,null,15,7]` → `[[3],[20,9],[15,7]]`.
`root = [1]` → `[[1]]`.

## Constraints
- `0 <= number of nodes <= 3000`
- `-100 <= node.val <= 100`

## Target complexity
Time O(n), space O(w).
