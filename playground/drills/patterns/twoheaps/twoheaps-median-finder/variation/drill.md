# Sliding window median

**Hard** · Two Heaps / running median — two heaps plus lazy deletion

## Goal
Return the median of every window of `k` consecutive values in `nums`, left to right.
The twist: values also leave the window. Instead of deleting from inside a heap, mark entries stale and discard them when they surface at a heap top.

## Contract
`median_sliding_window(nums: List[int], k: int) -> List[float]`
- `1 <= k <= len(nums)`; the result has `len(nums) - k + 1` values.
- The median of an even-sized window is the mean of its two middle values.

## Edge cases
- `k = 1`: every value is its own median.
- `k = len(nums)`: one median for the whole list.
- Many duplicates (stale and live entries with equal values).
- Even `k`.

## Examples
`nums = [1, 3, -1, -3, 5, 3, 6, 7], k = 3` → `[1.0, -1.0, -1.0, 3.0, 5.0, 6.0]`.
The first window `[1, 3, -1]` sorts to `[-1, 1, 3]`, median `1`.
`nums = [5], k = 1` → `[5.0]`.

## Constraints
- `1 <= len(nums) <= 3000`
- `-2^31 <= nums[i] <= 2^31 - 1`

## Target complexity
Time O(n log n), space O(n).
