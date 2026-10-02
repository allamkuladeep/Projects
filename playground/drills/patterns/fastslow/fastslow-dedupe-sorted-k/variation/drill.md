# Dedupe an unsorted list, keeping first occurrences

**Medium** · Read/Write pointers (in-place) — write pointer plus a seen set

## Goal
Remove repeated values from an unsorted list in place, keeping the first occurrence of each value in its original order, then shrink the list. The mutated list is what gets checked.
The twist: equal values are not adjacent, so the keep test is a set lookup instead of a neighbour comparison.

## Contract
`dedupe_keep_first(nums: List[int]) -> None`
- Mutate `nums` and finish with `del nums[w:]`. Do not rebind `nums`.

## Edge cases
- Empty list stays empty.
- All values equal: one copy remains.
- All values distinct: unchanged.

## Examples
`nums = [3, 1, 3, 2, 1]` becomes `[3, 1, 2]`.
`nums = [5, 5]` becomes `[5]`.

## Constraints
- `0 <= len(nums) <= 20000`
- `-10^4 <= nums[i] <= 10^4`

## Target complexity
Time O(n), space O(n).
