# Longest non-decreasing subsequence

**Medium** · LIS / subsequence DP — the same tails array with an upper-bound search

## Goal
Return the length of the longest subsequence where each value is `>=` the previous one.
The twist: a value equal to a tail may extend it, so search with `bisect_right`.

## Contract
`lnds_length(nums: List[int]) -> int`

- Non-decreasing means `seq[k] <= seq[k + 1]` for every k.

## Edge cases
- Empty list returns `0`.
- All values equal returns `len(nums)`.
- A strictly decreasing list returns `1`.

## Examples
`nums = [1, 3, 3, 2, 2, 4]` → `4` (`1, 3, 3, 4` or `1, 2, 2, 4`).

`nums = [7, 7, 7]` → `3`.

## Constraints
- `0 <= len(nums) <= 15000`
- `-10^9 <= nums[i] <= 10^9`

## Target complexity
Time O(n log n), space O(n).
