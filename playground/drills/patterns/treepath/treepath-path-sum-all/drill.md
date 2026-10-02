# All root-to-leaf paths with a target sum

**Medium** · Root-to-leaf paths & LCA — DFS with an explicit path that is pushed and popped

## Goal
Return every root-to-leaf path whose values add up to `target`.
Practise the path-backtracking template: one mutable path, push before recursing, pop after.

## Contract
`path_sum(root: Optional[TreeNode], target: int) -> List[List[int]]`
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.
- Each path is listed root first. The paths may be returned in any order.

## Edge cases
- Empty tree returns `[]`.
- Values may be negative, so you cannot stop early when the running sum passes `target`.
- A node with one child is not a leaf.

## Examples
`root = [5,4,8,11,null,13,4,7,2,null,null,5,1], target = 22` → `[[5,4,11,2],[5,8,4,5]]`.
`root = [1,2,3], target = 5` → `[]`.

## Constraints
- `0 <= number of nodes <= 2000`
- `-5 <= node.val <= 5`, `-100 <= target <= 100`

## Target complexity
Time O(n * h), space O(h).
