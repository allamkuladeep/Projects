# Leftmost index of the range minimum

**Medium** · Sparse table — a table of indices with a tie-breaking combine

## Goal
Answer static range queries that ask **where** the minimum is, not what it is: return the leftmost index holding the minimum of each range.
This is the building block behind LCA via Euler tours.

## Contract
`range_argmin_queries(nums: List[int], queries: List[List[int]]) -> List[int]`

- Each query is `[l, r]` with `0 <= l <= r < len(nums)`.
- Return the smallest index `i` in `[l, r]` with `nums[i] == min(nums[l..r])`, for each query.

## Edge cases
- Ties: several indices share the minimum (the smallest index wins).
- Single-element ranges return `l`.
- No queries returns `[]`.

## Examples
`nums = [3, 1, 4, 1, 5, 9, 2]`, `queries = [[0, 6], [2, 6], [4, 5], [3, 3], [1, 3]]` → `[1, 3, 4, 3, 1]`.
In `[0, 6]` the minimum 1 sits at indices 1 and 3, so the answer is `1`; in `[2, 6]` only index 3 holds a 1.

## Constraints
- `1 <= len(nums) <= 3000`, `0 <= len(queries) <= 3000`
- `-10^9 <= nums[i] <= 10^9` (gen often uses small ranges to create ties)

## Target complexity
Time O(n log n + q), space O(n log n).
