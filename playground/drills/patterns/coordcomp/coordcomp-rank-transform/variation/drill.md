# Count distinct values below each query (bisect)

**Easy** · Coordinate compression — rank lookup for values outside the set via `bisect`

## Goal
For each query `q`, return how many distinct values of `nums` are strictly less than `q`.
The twist: queries need not be in `nums`, so a dict lookup is not enough; binary-search the compressed list instead.

## Contract
`count_less_distinct(nums: List[int], queries: List[int]) -> List[int]`
- One answer per query, in query order.

## Edge cases
- Empty `nums`: every answer is `0`.
- Empty `queries` returns `[]`.
- A query equal to a value of `nums` does not count that value.

## Examples
`nums = [5, 1, 5, 3], queries = [0, 1, 2, 5, 6]` → `[0, 0, 1, 2, 3]` (distinct values 1, 3, 5).
`nums = [], queries = [3]` → `[0]`.

## Constraints
- `0 <= len(nums), len(queries) <= 10000`
- `-10^9 <= nums[i], queries[j] <= 10^9`

## Target complexity
Time O((n + q) log n), space O(n).
