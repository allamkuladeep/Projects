# Minimum of a rotated sorted array

**Medium** · Classic Binary Search on index — compare mid with the right end to locate the pivot

## Goal
Return the minimum of a rotated sorted list of distinct integers.
The twist: there is no target. The predicate "nums[i] <= nums[-1]" is false then true along the list, and the minimum is where it first becomes true.

## Contract
`find_min(nums: List[int]) -> int`

- `nums` is non-empty with distinct values.

## Edge cases
- A single element.
- No rotation (the minimum is `nums[0]`).
- Rotation by `n - 1` (the minimum is the last element).

## Examples
`nums = [3, 4, 5, 1, 2]` → `1`.

`nums = [11, 13, 15, 17]` → `11` (not rotated).

## Constraints
- `1 <= len(nums) <= 10000`, distinct values
- `-10^9 <= nums[i] <= 10^9`

## Target complexity
Time O(log n), space O(1).
