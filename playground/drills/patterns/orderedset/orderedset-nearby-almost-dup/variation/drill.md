# Maximum subarray sum not exceeding k

**Hard** · Ordered set via bisect (sorted list) — prefix sums kept sorted; ceiling query per step

## Goal
Return the largest sum of a non-empty contiguous subarray that is `<= k`.
The twist: Kadane does not work with an upper bound. Instead, for each prefix sum `p`, find the smallest earlier prefix `q >= p - k` in a sorted list of prefixes.

## Contract
`max_sum_at_most_k(nums: List[int], k: int) -> int`

- At least one subarray has sum `<= k` (generated tests guarantee `k >= min(nums)`).

## Edge cases
- A single element equal to `k` or below it.
- All subarrays with positive sums exceed `k`; the answer is negative.
- Mixed signs where the best subarray is in the middle.

## Examples
`nums = [2, 2, -1], k = 3` → `3` (`2 + 2 - 1`).

`nums = [5, -4, 3], k = 2` → `1` (`5 - 4`).

## Constraints
- `1 <= len(nums) <= 5000`
- `-10^4 <= nums[i] <= 10^4`
- `min(nums) <= k <= 10^8`

## Target complexity
Time O(n log n) searches plus O(n) list shifts per insert, space O(n).
