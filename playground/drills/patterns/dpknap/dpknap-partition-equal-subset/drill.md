# Partition into two equal-sum subsets

**Medium** · Knapsack / Unbounded — boolean 0/1 subset-sum over half the total

## Goal
Return whether `nums` can be split into two groups with equal sums (every element goes to exactly one group).
Practise 0/1 subset-sum feasibility: a boolean row over sums, updated in reverse for each number.

## Contract
`can_partition(nums: List[int]) -> bool`

- Returns `True` if some subset sums to exactly half of `sum(nums)`.

## Edge cases
- A single element returns `False`.
- An odd total returns `False`.
- One element larger than the sum of all the others.

## Examples
`nums = [1, 5, 11, 5]` → `True` (`[1, 5, 5]` and `[11]`).

`nums = [1, 2, 3, 5]` → `False` (the total 11 is odd).

## Constraints
- `1 <= len(nums) <= 60`
- `1 <= nums[i] <= 100`, and `sum(nums) <= 3000`

## Target complexity
Time O(n * S), space O(S), where S = sum(nums) / 2.
