# First missing positive

**Hard** · Cyclic Sort / index-as-hash — place values 1..n at index v - 1, ignore the rest

## Goal
Return the smallest positive integer that does not appear in `nums`, in O(n) time and O(1) extra space.
Practise cyclic sort with out-of-range values and duplicates: only `1..n` can be placed, and a slot that already holds its value stops the swapping.

## Contract
`first_missing_positive(nums: List[int]) -> int`
- You may reorder `nums` in place.

## Edge cases
- Empty list returns `1`.
- No positive values returns `1`.
- `nums` is a permutation of `1..n`: returns `n + 1`.
- Duplicates and values larger than `n`.

## Examples
`nums = [1, 2, 0]` → `3`.
`nums = [3, 4, -1, 1]` → `2`.
`nums = [7, 8, 9, 11, 12]` → `1`.

## Constraints
- `0 <= n = len(nums) <= 15000`
- `-5 <= nums[i] <= 2 * n + 2`

## Target complexity
Time O(n), space O(1).
