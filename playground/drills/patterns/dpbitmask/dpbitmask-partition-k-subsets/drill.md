# Partition into k equal-sum subsets

**Medium** · Bitmask / memoized state DP — the used-set mask determines the partial bucket

## Goal
Return whether `nums` can be split into `k` non-empty groups that all have the same sum.
Practise mask DP where the state is "which items are used" and the current bucket's fill is derived from it.

## Contract
`can_partition_k(nums: List[int], k: int) -> bool`

- Every number goes to exactly one group; `1 <= k <= len(nums)`.

## Edge cases
- `k == 1` returns `True`.
- A total not divisible by `k` returns `False`.
- An element larger than `total / k` returns `False`.

## Examples
`nums = [4, 3, 2, 3, 5, 2, 1], k = 4` → `True` (`[5]`, `[1, 4]`, `[2, 3]`, `[2, 3]`).

`nums = [1, 2, 3, 4], k = 3` → `False`.

## Constraints
- `1 <= len(nums) <= 14`, `1 <= k <= len(nums)`
- `1 <= nums[i] <= 100`

## Target complexity
Time O(2^n * n), space O(2^n).
