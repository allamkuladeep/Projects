# Closest subsequence sum (meet in the middle)

**Hard** · Meet in the middle — enumerate each half's subset sums, sort one side, binary-search the other

## Goal
Choose any subsequence of `nums` (possibly empty) so that its sum is as close as possible to `goal`. Return the smallest `abs(sum - goal)`.
Practise meet in the middle: `2 * 2^(n/2)` half-sums replace `2^n` subsets.

## Contract
`min_abs_difference(nums: List[int], goal: int) -> int`

- The empty subsequence (sum `0`) is allowed.

## Edge cases
- Empty `nums` returns `abs(goal)`.
- A goal no subset can reach, far below or above every subset sum.
- Negative numbers and duplicates.

## Examples
`nums = [5, -7, 3, 5], goal = 6` → `0` (take all four: `5 - 7 + 3 + 5 = 6`).

`nums = [7, -9, 15, -2], goal = -5` → `1` (`7 - 9 - 2 = -4`).

## Constraints
- `0 <= len(nums) <= 30` (2^30 subsets is too many to enumerate)
- `-10^7 <= nums[i] <= 10^7`, `-10^9 <= goal <= 10^9`

## Target complexity
Time O(2^(n/2) * n), space O(2^(n/2)).
