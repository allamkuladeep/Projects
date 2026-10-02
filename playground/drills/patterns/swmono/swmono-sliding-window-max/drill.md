# Sliding window maximum (monotonic deque)
**Hard** · Monotonic Deque (window max/min) — a decreasing deque of indices; the front is the max
## Goal
Return the maximum of every window of `k` consecutive values, left to right. Practise the
monotonic queue: each index enters and leaves the deque once, so the whole scan is O(n).
## Contract
`max_sliding_window(nums: List[int], k: int) -> List[int]`
- The result has `len(nums) - k + 1` values.
## Edge cases
- `k = 1` returns `nums`; `k = len(nums)` returns `[max(nums)]`.
- Duplicates and strictly decreasing runs.
## Examples
`nums = [1, 3, -1, -3, 5, 3, 6, 7], k = 3` → `[3, 3, 5, 5, 6, 7]`.
`nums = [9, 1, 2], k = 2` → `[9, 2]`.
## Constraints
- `1 <= k <= len(nums) <= 2500`
- `-10^4 <= nums[i] <= 10^4`
## Target complexity
Time O(n), space O(k).
