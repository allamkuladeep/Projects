# Maximum subarray sum

**Medium** · Kadane / running best — best-ending-here vs global best

## Goal
Return the largest sum of a non-empty contiguous subarray.
Practise Kadane's template: keep the best sum ending at the current index, and the best seen so far.

## Contract
`max_subarray(nums: List[int]) -> int`
- `nums` is non-empty; the subarray must contain at least one value.

## Edge cases
- A single value returns that value.
- All values negative returns the largest (least negative) value.
- Zeros and long runs of positives.

## Examples
`nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]` → `6` (the subarray `[4, -1, 2, 1]`).
`nums = [-3, -1, -2]` → `-1`.

## Constraints
- `1 <= len(nums) <= 15000`
- `-100 <= nums[i] <= 100`

## Target complexity
Time O(n), space O(1).
