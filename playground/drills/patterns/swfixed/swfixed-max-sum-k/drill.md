# Maximum sum of a window of size k

**Easy** · Sliding Window (fixed size) — add the right value, drop the left value

## Goal
Return the largest sum of any `k` consecutive values of `nums`.
Practise the fixed-window template: build the first window, then slide it one step at a time in O(1).

## Contract
`max_sum_window(nums: List[int], k: int) -> int`
- `1 <= k <= len(nums)`.

## Edge cases
- `k == len(nums)`: the answer is the total.
- `k == 1`: the answer is the maximum value.
- All values negative.

## Examples
`nums = [1, 12, -5, -6, 50, 3], k = 4` → `51` (window `[12, -5, -6, 50]`).
`nums = [-1, -2, -3], k = 2` → `-3`.

## Constraints
- `1 <= len(nums) <= 30000`
- `1 <= k <= len(nums)`
- `-10^4 <= nums[i] <= 10^4`

## Target complexity
Time O(n), space O(1).
