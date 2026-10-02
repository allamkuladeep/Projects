# O(1) range-minimum queries with a sparse table

**Medium** · Sparse table — answer each query with two overlapping power-of-two windows

## Goal
Answer many static range-minimum queries: build a sparse table once, then answer each query in O(1).

## Contract
`range_min_queries(nums: List[int], queries: List[List[int]]) -> List[int]`

- Each query is `[l, r]` with `0 <= l <= r < len(nums)`.
- Return `min(nums[l..r])` for every query, in order.
- `nums` never changes between queries.

## Edge cases
- No queries returns `[]`.
- Single-element ranges, the whole array, repeated queries.
- Range lengths that are not powers of two (the two windows overlap).

## Examples
`nums = [4, 6, 1, 5, 7, 3]`, `queries = [[0, 1], [1, 4], [3, 5], [4, 4], [0, 5]]` → `[4, 1, 3, 7, 1]`.
For `[3, 5]` (length 3), `k = 1`: windows `[3, 4]` (min 5) and `[4, 5]` (min 3) overlap at index 4, and the answer is `3`.

## Constraints
- `1 <= len(nums) <= 3000`, `0 <= len(queries) <= 3000`
- `-10^9 <= nums[i] <= 10^9`

## Target complexity
Time O(n log n + q), space O(n log n).
