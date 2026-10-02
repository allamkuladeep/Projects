# Number of longest increasing subsequences

**Medium** · LIS / subsequence DP — O(n^2) table that carries a count next to each length

## Goal
Return how many strictly increasing subsequences have the maximum length, modulo `10^9 + 7`. Subsequences are counted by index sets.
Practise the classic O(n^2) LIS table, extended with a second array that counts the ways to reach each length.

## Contract
`count_lis(nums: List[int]) -> int`

- Two subsequences are different when they use a different set of indices, even with equal values.
- Returns the count modulo `1_000_000_007`.

## Edge cases
- A single element returns `1`.
- All values equal: every single element is a longest subsequence, so the answer is `n`.
- Patterns like `[2, 1, 4, 3, 6, 5, ...]` whose count doubles with every pair.

## Examples
`nums = [1, 3, 5, 4, 7]` → `2` (`1, 3, 4, 7` and `1, 3, 5, 7`).

`nums = [2, 2, 2, 2, 2]` → `5`.

## Constraints
- `1 <= len(nums) <= 400`
- `-10^6 <= nums[i] <= 10^6`

## Target complexity
Time O(n^2), space O(n).
