# Count of range sums

**Hard** · Segment Tree / Fenwick (BIT) — Fenwick tree over compressed prefix sums

## Goal
Count the pairs `i <= j` whose subarray sum `nums[i] + ... + nums[j]` lies in `[lower, upper]`.
The twist: the Fenwick tree indexes prefix sums, and each query is a value window turned into a rank window with `bisect`.

## Contract
`count_range_sum(nums: List[int], lower: int, upper: int) -> int`
- `lower <= upper`.

## Edge cases
- A single value inside or outside the range.
- Negative values and zero sums.
- `lower == upper`.

## Examples
`nums = [-2, 5, -1], lower = -2, upper = 2` → `3` (the ranges `[0, 0]`, `[2, 2]` and `[0, 2]` sum to -2, -1 and 2).
`nums = [0], lower = 0, upper = 0` → `1`.

## Constraints
- `1 <= len(nums) <= 2000`
- `-2^31 <= nums[i] <= 2^31 - 1`
- `-10^5 <= lower <= upper <= 10^5`

## Target complexity
Time O(n log n), space O(n).
