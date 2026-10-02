# First and last position of a target

**Medium** · Classic Binary Search on index — lower_bound with a half-open window, twice

## Goal
In a list sorted in non-decreasing order, return the first and last index of `target`, or `[-1, -1]` if it is absent.
Practise the lower-bound template: the loop invariant is "everything left of `lo` is `< x`, everything from `hi` on is `>= x`".

## Contract
`search_range(nums: List[int], target: int) -> List[int]`

- `nums` is sorted ascending and may contain duplicates.
- Returns `[first, last]`.

## Edge cases
- Empty list returns `[-1, -1]`.
- Target smaller than every element or larger than every element.
- Every element equals the target: `[0, n - 1]`.
- Target between two existing values returns `[-1, -1]`.

## Examples
`nums = [5, 7, 7, 8, 8, 10], target = 8` → `[3, 4]`.

`nums = [5, 7, 7, 8, 8, 10], target = 6` → `[-1, -1]`.

## Constraints
- `0 <= len(nums) <= 10000`
- `-10^9 <= nums[i], target <= 10^9`, `nums` sorted ascending

## Target complexity
Time O(log n), space O(1).
