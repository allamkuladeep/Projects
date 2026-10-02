# Maximum product subarray

**Medium** · Kadane / running best — product variant tracks both max and min

## Goal
Return the largest product of a non-empty contiguous subarray.
Practise the product form of Kadane: keep the max and the min product ending at the current index.

## Contract
`max_product(nums: List[int]) -> int`
- `nums` is non-empty.

## Edge cases
- A single value returns that value (possibly negative).
- Zeros split the list; a zero can be the answer.
- An odd number of negatives: the best product drops one end.

## Examples
`nums = [2, 3, -2, 4]` → `6` (`[2, 3]`).
`nums = [-2, 3, -4]` → `24` (the whole list).
`nums = [-2, 0, -1]` → `0`.

## Constraints
- `1 <= len(nums) <= 15000`
- `-3 <= nums[i] <= 3`; at most 16 non-zero values in a row, so every product fits in 32 bits

## Target complexity
Time O(n), space O(1).
