# Longest subarray with equal 0s and 1s

**Medium** · Prefix Sum + HashMap — first-seen index of each prefix sum

## Goal
Given a list of 0s and 1s, return the length of the longest contiguous subarray with as many 0s as 1s.
Practise the "first index of each prefix value" variant of prefix sums, used for longest-subarray questions.

## Contract
`find_max_length(nums: List[int]) -> int`
- Every value is `0` or `1`. Return `0` when no balanced subarray exists.

## Edge cases
- Empty list returns `0`.
- All zeros or all ones returns `0`.
- The whole list is balanced: return `len(nums)`.

## Examples
`nums = [0, 1]` → `2`.
`nums = [0, 0, 1, 0, 0, 0, 1, 1]` → `6` (indices 2..7: `1, 0, 0, 0, 1, 1`).

## Constraints
- `0 <= len(nums) <= 20000`
- `nums[i]` is `0` or `1`

## Target complexity
Time O(n), space O(n).
