# Maximum circular subarray sum

**Medium** · Kadane / running best — run Kadane for the max and for the min at once

## Goal
`nums` is circular: the element after the last one is the first one. Return the largest sum of a non-empty subarray that uses each position at most once.
The twist: a wrapping subarray equals the total minus a minimum non-wrapping subarray.

## Contract
`max_circular_subarray(nums: List[int]) -> int`
- `nums` is non-empty. A subarray may wrap around the end but cannot repeat an index.

## Edge cases
- A single value returns that value.
- All values negative: the answer is the largest value (the "total minus minimum" form would be an empty subarray).
- The best subarray is the whole list.

## Examples
`nums = [1, -2, 3, -2]` → `3`.
`nums = [5, -3, 5]` → `10` (wrap: `5` at the end, then `5` at the start).
`nums = [-3, -2, -3]` → `-2`.

## Constraints
- `1 <= len(nums) <= 15000`
- `-100 <= nums[i] <= 100`

## Target complexity
Time O(n), space O(1).
