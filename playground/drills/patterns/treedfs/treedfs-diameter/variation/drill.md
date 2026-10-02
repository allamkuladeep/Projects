# Longest univalue path

**Easy** · Tree DFS (recursive, bottom-up) — same bottom-up template, but an arm only grows through equal values

## Goal
Return the number of edges on the longest path in which every node has the same value.
Same template as the diameter: return a one-sided length to the parent and update a global best with the two-sided length.

## Contract
`longest_univalue_path(root: Optional[TreeNode]) -> int`
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.

## Edge cases
- Empty tree or a single node returns `0`.
- All values equal: the answer is the diameter.

## Examples
`root = [5,4,5,1,1,null,5]` → `2` (the path `5 → 5 → 5` on the right).
`root = [1,4,5,4,4,null,5]` → `2` (the path `4 → 4 → 4`).

## Constraints
- `0 <= number of nodes <= 3000`
- `0 <= node.val <= 2`

## Target complexity
Time O(n), space O(h).
