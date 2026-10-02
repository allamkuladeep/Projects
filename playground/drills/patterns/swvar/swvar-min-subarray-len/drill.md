# Shortest subarray with sum at least target

**Medium** · Sliding Window (variable size) — shortest valid window, shrink while still valid

## Goal
Return the length of the shortest contiguous subarray whose sum is at least `target`, or `0` if none exists.
Practise the "shortest window" form: shrink while the window is still valid and record the length each time.

## Contract
`min_subarray_len(target: int, nums: List[int]) -> int`
- All values are positive; `target >= 1`.

## Edge cases
- Empty list returns `0`.
- The total is below `target`: returns `0`.
- One value alone reaches `target`: returns `1`.

## Examples
`target = 7, nums = [2, 3, 1, 2, 4, 3]` → `2` (`[4, 3]`).
`target = 11, nums = [1, 1, 1, 1, 1, 1, 1, 1]` → `0`.

## Constraints
- `0 <= len(nums) <= 15000`
- `1 <= nums[i] <= 100`
- `1 <= target <= 100 * len(nums) + 100`

## Target complexity
Time O(n), space O(1).
