# All numbers that disappeared from 1..n

**Easy** · Cyclic Sort / index-as-hash — negate the slot of each value seen

## Goal
`nums` has length `n` and every value is in `1..n`; some values repeat, so others are missing. Return the missing values in ascending order.
The twist: duplicates are allowed, so use index-as-hash marking (negate `nums[v - 1]`) instead of a perfect permutation.

## Contract
`find_disappeared(nums: List[int]) -> List[int]`
- Return the missing values sorted ascending. You may modify `nums`.

## Edge cases
- Empty list returns `[]`.
- A permutation of `1..n` returns `[]`.
- All values equal: every other value is missing.

## Examples
`nums = [4, 3, 2, 7, 8, 2, 3, 1]` → `[5, 6]`.
`nums = [1, 1]` → `[2]`.

## Constraints
- `0 <= n = len(nums) <= 15000`
- `1 <= nums[i] <= n`

## Target complexity
Time O(n), space O(1) besides the output.
