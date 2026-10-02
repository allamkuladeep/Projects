# House robber on a circle

**Medium** · 1-D DP (linear sequence) — split a circular constraint into two linear DPs

## Goal
The houses now form a circle, so house `0` and house `n - 1` are adjacent. Return the largest total of non-adjacent houses.
The twist: run the line DP on `nums[1:]` and on `nums[:-1]` and take the better answer.

## Contract
`rob_circle(nums: List[int]) -> int`

- Indices `i` and `(i + 1) % n` are adjacent for `n >= 2`.
- With one house, that house can be robbed.

## Edge cases
- Empty list returns `0`.
- A single house returns its value.
- Two houses return the larger one.

## Examples
`nums = [2, 3, 2]` → `3` (houses 0 and 2 touch on the circle, so rob only house 1).

`nums = [1, 2, 3, 1]` → `4` (houses 0 and 2).

## Constraints
- `0 <= len(nums) <= 20000`
- `0 <= nums[i] <= 10^4`

## Target complexity
Time O(n), space O(1).
