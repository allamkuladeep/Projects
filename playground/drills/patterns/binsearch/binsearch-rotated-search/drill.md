# Search in a rotated sorted array

**Medium** · Classic Binary Search on index — decide which half is sorted, then test the target against it

## Goal
A sorted list of distinct integers was rotated at an unknown pivot (e.g. `[0,1,2,4,5,6,7]` → `[4,5,6,7,0,1,2]`). Return the index of `target`, or `-1`.
Practise binary search with a modified decision rule: one half is always sorted, and its endpoints tell you whether the target can be inside it.

## Contract
`search_rotated(nums: List[int], target: int) -> int`

- Values are distinct. The rotation amount may be 0 (the list is just sorted).

## Edge cases
- Empty list returns `-1`.
- No rotation, or rotation by `n - 1`.
- Target is the first, the last, or the minimum element.
- Target absent but within the value range.

## Examples
`nums = [4, 5, 6, 7, 0, 1, 2], target = 0` → `4`.

`nums = [4, 5, 6, 7, 0, 1, 2], target = 3` → `-1`.

## Constraints
- `0 <= len(nums) <= 10000`, distinct values
- `-10^9 <= nums[i], target <= 10^9`

## Target complexity
Time O(log n), space O(1).
