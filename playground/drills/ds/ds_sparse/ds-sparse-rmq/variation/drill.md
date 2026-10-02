# Range GCD queries with a sparse table

**Medium** · Sparse table — any idempotent operation (min, max, gcd) can use the overlapping-window query

## Goal
Reuse the sparse-table query trick with `gcd` instead of `min`.

## Contract
`range_gcd_queries(nums: List[int], queries: List[List[int]]) -> List[int]`

- Each query is `[l, r]` with `0 <= l <= r < len(nums)`; return `gcd(nums[l], ..., nums[r])` for each.

## Edge cases
- Single-element ranges return the element itself.
- No queries returns `[]`.
- Ranges whose gcd is 1, and arrays of equal values.

## Examples
`nums = [12, 18, 6, 9, 27]`, `queries = [[0, 1], [0, 4], [3, 4], [2, 2]]` → `[6, 3, 9, 6]`.

## Constraints
- `1 <= len(nums) <= 3000`, `0 <= len(queries) <= 3000`
- `1 <= nums[i] <= 10^9`

## Target complexity
Time O(n log n log V + q log V), space O(n log n).
