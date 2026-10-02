# Reverse pairs (nums[i] > 2 * nums[j])

**Hard** · Divide & Conquer / Recursion — count with two pointers before each merge

## Goal
Count the pairs `i < j` with `nums[i] > 2 * nums[j]`.
The twist: the counting condition differs from the merge order, so count crossing pairs in a separate two-pointer pass over the two sorted halves, then merge.

## Contract
`reverse_pairs(nums: List[int]) -> int`

## Edge cases
- Empty or single-value list: `0`.
- Negative values (`-4 > 2 * -3` holds).
- Equal values: `x > 2 * x` holds only for negative `x`.

## Examples
`nums = [1, 3, 2, 3, 1]` → `2` (pairs `(3, 1)` at indices 1, 4 and 3, 4).
`nums = [2, 4, 3, 5, 1]` → `3`.

## Constraints
- `0 <= len(nums) <= 2500`
- `-2^31 <= nums[i] <= 2^31 - 1`

## Target complexity
Time O(n log n), space O(n).
