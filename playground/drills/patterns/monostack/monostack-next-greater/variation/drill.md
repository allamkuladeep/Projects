# Next greater element in a circular array

**Medium** · Monotonic Stack — two passes over the array, push only in the first

## Goal
Same as next greater, but the array is circular: after the last element the search continues from index 0.
The twist: simulate the wrap-around by scanning indices `0 .. 2n-1` and reading `nums[i % n]`.

## Contract
`next_greater_circular(nums: List[int]) -> List[int]`

- `ans[i]` is the first value strictly greater than `nums[i]` met while walking right and wrapping around, or `-1`.

## Edge cases
- Empty input returns `[]`.
- Every copy of the maximum returns `-1`.
- A single element returns `[-1]`.

## Examples
`nums = [1, 2, 1]` → `[2, -1, 2]`: the last `1` wraps around to the `2`.

`nums = [3, 8, 4, 1, 2]` → `[8, -1, 8, 2, 3]`.

## Constraints
- `0 <= len(nums) <= 10000`
- `-10^9 <= nums[i] <= 10^9`

## Target complexity
Time O(n), space O(n).
