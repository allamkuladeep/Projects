# Average of each level

**Medium** · Tree BFS / level order — same level loop, aggregate each level

## Goal
Return the average value of the nodes on each level, top to bottom.
The level-sized loop again: here you aggregate the whole level instead of picking one node.

## Contract
`average_of_levels(root: Optional[TreeNode]) -> List[float]`
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.
- Answers within `1e-6` of the exact average are accepted.

## Edge cases
- Empty tree returns `[]`.
- Negative values can make an average negative.

## Examples
`root = [3,9,20,null,null,15,7]` → `[3.0, 14.5, 11.0]`.
`root = []` → `[]`.

## Constraints
- `0 <= number of nodes <= 3000`
- `-100 <= node.val <= 100`

## Target complexity
Time O(n), space O(w).
