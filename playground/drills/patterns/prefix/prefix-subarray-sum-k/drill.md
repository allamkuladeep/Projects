# Count subarrays with sum k

**Medium** · Prefix Sum + HashMap — running sum plus a map of seen prefix sums

## Goal
Count the non-empty contiguous subarrays whose sum equals `k`. Values may be negative, so a sliding window does not work.
Practise the prefix-sum + hash map template: at each index, count earlier prefixes equal to `running_sum - k`.

## Contract
`subarray_sum(nums: List[int], k: int) -> int`

## Edge cases
- Empty list returns `0`.
- Negative values and zeros (zeros create many overlapping subarrays with the same sum).
- `k == 0`.

## Examples
`nums = [1, 1, 1], k = 2` → `2` (indices 0..1 and 1..2).
`nums = [1, -1, 0], k = 0` → `3` (`[1, -1]`, `[0]`, `[1, -1, 0]`).

## Constraints
- `0 <= len(nums) <= 20000`
- `-10 <= nums[i] <= 10`
- `-20 <= k <= 20`

## Target complexity
Time O(n), space O(n).
