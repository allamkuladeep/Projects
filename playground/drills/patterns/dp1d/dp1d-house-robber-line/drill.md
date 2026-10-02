# House robber on a line

**Medium** · 1-D DP (linear sequence) — `dp[i]` from `dp[i-1]` and `dp[i-2]` with two rolling variables

## Goal
Houses stand in a row and `nums[i]` is the cash in house `i`. You cannot rob two adjacent houses. Return the largest total you can rob.
Practise the 1-D DP recurrence `best[i] = max(best[i-1], best[i-2] + nums[i])` and shrink it to two variables.

## Contract
`rob(nums: List[int]) -> int`

- Returns the maximum sum over subsets of indices with no two consecutive indices.
- Robbing nothing is allowed, so the answer is never negative.

## Edge cases
- Empty list returns `0`.
- A single house returns its value.
- Houses with `0` cash.

## Examples
`nums = [2, 7, 9, 3, 1]` → `12` (rob houses 0, 2 and 4: `2 + 9 + 1`).

`nums = []` → `0`.

## Constraints
- `0 <= len(nums) <= 20000`
- `0 <= nums[i] <= 10^4`

## Target complexity
Time O(n), space O(1).
