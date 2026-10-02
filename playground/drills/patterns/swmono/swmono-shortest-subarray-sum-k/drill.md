# Shortest subarray with sum at least k (negatives allowed)
**Hard** · Monotonic Deque (window max/min) — monotonic deque over prefix sums
## Goal
Return the length of the shortest non-empty contiguous subarray with sum `>= k`, or `-1` if none
exists. Values can be negative, so a plain sliding window fails. Practise a monotonic deque of
prefix-sum indices.
## Contract
`shortest_subarray(nums: List[int], k: int) -> int`
## Edge cases
- No qualifying subarray returns `-1`.
- A single element `>= k` returns `1`.
- Negative values in the middle of the best window.
## Examples
`nums = [2, -1, 2], k = 3` → `3`.
`nums = [84, -37, 32, 40, 95], k = 167` → `3` (`[32, 40, 95]`).
## Constraints
- `1 <= len(nums) <= 2500`
- `-10^5 <= nums[i] <= 10^5`, `1 <= k <= 10^9`
## Target complexity
Time O(n), space O(n).
