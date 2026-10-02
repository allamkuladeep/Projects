# Merge sort
**Medium** · Sorting & custom comparators — divide, sort halves, merge with two pointers
## Goal
Return a new list with the values of `nums` in ascending order. Practise top-down merge sort and
the linear merge step.
## Contract
`merge_sort(nums: List[int]) -> List[int]`
- Do not call `sorted()` or `list.sort()`; that is the technique being practised.
## Edge cases
- Empty list or one element.
- Duplicates, negatives, already-sorted and reverse-sorted input.
## Examples
`nums = [5, 2, 3, 1]` → `[1, 2, 3, 5]`.
`nums = [5, 1, 1, 2, 0, 0]` → `[0, 0, 1, 1, 2, 5]`.
## Constraints
- `0 <= len(nums) <= 1500`
- `-10^9 <= nums[i] <= 10^9`
## Target complexity
Time O(n log n), space O(n).
