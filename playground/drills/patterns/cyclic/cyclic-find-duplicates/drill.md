# Find all duplicates in 1..n

**Medium** · Cyclic Sort / index-as-hash — sign of `nums[v - 1]` records whether `v` was seen

## Goal
`nums` has length `n`, every value is in `1..n`, and each value appears once or twice. Return the values that appear twice, using O(1) extra space.
Practise index-as-hash: the sign of `nums[v - 1]` is the "seen" bit for value `v`.

## Contract
`find_duplicates(nums: List[int]) -> List[int]`
- Each duplicated value appears once in the result. The order of the result does not matter. You may modify `nums`.

## Edge cases
- Empty list or a single value returns `[]`.
- No duplicates returns `[]`.
- Up to `n / 2` duplicated values.

## Examples
`nums = [4, 3, 2, 7, 8, 2, 3, 1]` → `[2, 3]`.
`nums = [1, 1, 2]` → `[1]`.

## Constraints
- `0 <= n = len(nums) <= 15000`
- `1 <= nums[i] <= n`; each value appears at most twice

## Target complexity
Time O(n), space O(1) besides the output.
