# Unique permutations of a list with duplicates

**Medium** · Subsets / Permutations / Combinations — used[] array plus sorted duplicate skipping

## Goal
Return every distinct ordering of `nums`. Equal values are interchangeable, so each distinct sequence appears once.
Practise the permutation template: fill positions left to right from the unused values, and prune duplicate branches.

## Contract
`permute_unique(nums: List[int]) -> List[List[int]]`
- Each permutation is a list whose order matters.
- The order of the permutations in the result does not matter.

## Edge cases
- One value: `[[x]]`.
- All values equal: exactly one permutation.
- All values distinct: `n!` permutations.
- Negative values.

## Examples
`nums = [1, 1, 2]` → `[[1, 1, 2], [1, 2, 1], [2, 1, 1]]`.
`nums = [0]` → `[[0]]`.

## Constraints
- `1 <= len(nums) <= 7`
- `-10 <= nums[i] <= 10`

## Target complexity
Time O(n * n!), space O(n) besides the output.
