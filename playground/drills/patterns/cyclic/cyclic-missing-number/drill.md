# Missing number in 0..n

**Easy** · Cyclic Sort / index-as-hash — swap each value into the slot equal to it

## Goal
`nums` holds `n` distinct values from `0..n`, so exactly one value of that range is missing. Return it.
Practise cyclic sort: put every value `v < n` at index `v`, then scan for the slot that is wrong.

## Contract
`missing_number(nums: List[int]) -> int`
- You may reorder `nums` in place.

## Edge cases
- Empty list returns `0`.
- The missing value is `n` (every slot ends up correct).
- The missing value is `0`.

## Examples
`nums = [3, 0, 1]` → `2`.
`nums = [0, 1]` → `2` (n = 2 is missing).
`nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]` → `8`.

## Constraints
- `0 <= n = len(nums) <= 15000`
- values are distinct and in `0..n`

## Target complexity
Time O(n), space O(1).
