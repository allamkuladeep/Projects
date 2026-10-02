# Longest increasing subsequence (patience sorting)

**Medium** · LIS / subsequence DP — tails array plus binary search instead of the O(n^2) table

## Goal
Return the length of the longest strictly increasing subsequence of `nums`.
Practise patience sorting: maintain the smallest tail for each subsequence length and binary-search where each value goes.

## Contract
`lis_length(nums: List[int]) -> int`

- A subsequence keeps the original order but may skip elements; "increasing" means strictly increasing.

## Edge cases
- Empty list returns `0`.
- All values equal returns `1`.
- A strictly decreasing list returns `1`.

## Examples
`nums = [10, 9, 2, 5, 3, 7, 101, 18]` → `4` (for example `2, 3, 7, 18`).

`nums = [7, 7, 7, 7]` → `1`.

## Constraints
- `0 <= len(nums) <= 15000` (the O(n^2) table is too slow at this size)
- `-10^9 <= nums[i] <= 10^9`

## Target complexity
Time O(n log n), space O(n).
