# Pivot index

**Easy** · Prefix Sum + HashMap — running left sum against a precomputed total

## Goal
Return the leftmost index `i` where the sum of the values strictly left of `i` equals the sum strictly right of `i`.
Practise the running-prefix template: one pass for the total, one pass with a running left sum.

## Contract
`pivot_index(nums: List[int]) -> int`
- An empty side sums to `0`. Return `-1` when no pivot exists.

## Edge cases
- Empty list returns `-1`.
- A single value: index `0` is the pivot (both sides are empty).
- Index `0` or the last index can be the pivot; negative values.

## Examples
`nums = [1, 7, 3, 6, 5, 6]` → `3` (1 + 7 + 3 = 11 = 5 + 6).
`nums = [2, 1, -1]` → `0` (left is empty, right is 1 + (-1) = 0).
`nums = [1, 2, 3]` → `-1`.

## Constraints
- `0 <= len(nums) <= 20000`
- `-5 <= nums[i] <= 5`

## Target complexity
Time O(n), space O(1).
