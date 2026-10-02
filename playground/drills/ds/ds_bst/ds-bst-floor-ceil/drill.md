# BST floor and ceiling by bounded descent

**Medium** · Binary search tree — record a candidate on every step, then move toward a closer one

## Goal
For each query `q`, return `[floor, ceil]`: the largest key `<= q` and the smallest key `>= q` in the BST.
Practise bounded descent: one root-to-leaf walk that keeps the best candidate on each side. Don't flatten the tree into a sorted list.

## Contract
`floor_ceil(root: Optional[TreeNode], queries: List[int]) -> List[List[Optional[int]]]`

- One `[floor, ceil]` pair per query, in query order.
- `None` when no key qualifies on that side.
- Keys are distinct. Trees use the LeetCode level-order wire format with `null` for missing children.

## Edge cases
- Empty tree: every answer is `[None, None]`.
- Query equal to a key: `[q, q]`.
- Query below the minimum (`floor` is `None`) or above the maximum (`ceil` is `None`).
- Skewed chains up to 300 deep.

## Examples
`root = [8, 4, 12, 2, 6, 10, 14], queries = [5, 8, 1, 15]` → `[[4, 6], [8, 8], [None, 2], [14, None]]`.
For `5`: at 8 go left (ceil 8), at 4 go right (floor 4), at 6 stop (ceil 6).

`root = [], queries = [3]` → `[[None, None]]`.

## Constraints
- `0 <= number of nodes <= 1000`, keys distinct
- `1 <= len(queries) <= max(1, number of nodes)`
- `-10^6 - 5 <= q, node.val <= 10^6 + 5`

## Target complexity
Time O(q * h), space O(1) besides the output.
