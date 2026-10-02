# Burst balloons

**Hard** · Interval / partition DP — choose the last split inside each range

## Goal
Bursting balloon `i` earns `left * nums[i] * right`, where `left` and `right` are its current neighbours (`1` past either end). Burst all balloons and return the largest total.
Practise interval DP where the state is a range and the choice is the last element removed inside it.

## Contract
`max_coins(nums: List[int]) -> int`

- After a burst the neighbours of the removed balloon become adjacent.

## Edge cases
- No balloons returns `0`.
- One balloon `x` returns `x`.
- Balloons with value `0`.

## Examples
`nums = [3, 1, 5, 8]` → `167` (burst 1, 5, 3, 8: `3*1*5 + 3*5*8 + 1*3*8 + 1*8*1`).

`nums = [1, 5]` → `10`.

## Constraints
- `0 <= len(nums) <= 60`
- `0 <= nums[i] <= 100`

## Target complexity
Time O(n^3), space O(n^2).
