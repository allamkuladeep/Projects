# Maximum subarray by divide and conquer

**Medium** · Divide & Conquer / Recursion — left, right, or crossing the middle

## Goal
Return the largest sum of a non-empty contiguous subarray.
Practise the divide-and-conquer split (Kadane solves this in O(n); here the point is the recursion): solve both halves, compute the best subarray crossing the midpoint, and take the maximum of the three.

## Contract
`max_subarray(nums: List[int]) -> int`
- The subarray must contain at least one value.

## Edge cases
- One value.
- All values negative: the answer is the largest single value.
- All values positive: the whole array.

## Examples
`nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]` → `6` (subarray `[4, -1, 2, 1]`).
`nums = [-3, -1, -2]` → `-1`.

## Constraints
- `1 <= len(nums) <= 3000`
- `-10^4 <= nums[i] <= 10^4`

## Target complexity
Time O(n log n), space O(log n) for the recursion.
