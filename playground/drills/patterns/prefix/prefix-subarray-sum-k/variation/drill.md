# Count subarrays with sum divisible by k

**Medium** · Prefix Sum + HashMap — key the map by prefix sum mod k

## Goal
Count the non-empty contiguous subarrays whose sum is divisible by `k`.
The twist: the map key is `prefix % k` instead of the prefix itself.

## Contract
`subarrays_div_by_k(nums: List[int], k: int) -> int`
- `k >= 1`. A sum of `0` is divisible by every `k`.

## Edge cases
- Empty list returns `0`.
- Negative values (their prefix remainders must still land in `0..k-1`).
- `k == 1`: every subarray counts, so the answer is `n * (n + 1) // 2`.

## Examples
`nums = [4, 5, 0, -2, -3, 1], k = 5` → `7`.
`nums = [0, 0], k = 3` → `3` (`[0]`, `[0]`, `[0, 0]`).

## Constraints
- `0 <= len(nums) <= 20000`
- `-50 <= nums[i] <= 50`
- `1 <= k <= 20`

## Target complexity
Time O(n), space O(k).
