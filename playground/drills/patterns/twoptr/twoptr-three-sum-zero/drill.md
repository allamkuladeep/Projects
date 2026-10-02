# Unique triplets that sum to zero

**Medium** · Two Pointers (opposite ends) — sort, fix one value, two-pointer the rest

## Goal
Return every distinct triplet of values `[a, b, c]` taken from three different indices with `a + b + c == 0`.
Practise the 3Sum template: sort, fix `i`, then converge `l` and `r` on the suffix while skipping duplicates.

## Contract
`three_sum(nums: List[int]) -> List[List[int]]`

- Each triplet is a list of three values. Triplets are distinct as multisets of values: `[-1, 0, 1]` and `[0, -1, 1]` are the same triplet and must appear once.
- The order of the triplets, and the order of values inside a triplet, do not matter.
- You may sort `nums` in place.

## Edge cases
- Fewer than three values returns `[]`.
- No triplet sums to zero returns `[]`.
- Many duplicates (for example all zeros) still give each triplet once.

## Examples
`nums = [-1, 0, 1, 2, -1, -4]` → `[[-1, -1, 2], [-1, 0, 1]]`.

`nums = [0, 0, 0, 0]` → `[[0, 0, 0]]`.

## Constraints
- `0 <= len(nums) <= 400`
- `|nums[i]| <= max(10, len(nums)^2 / 4)`

## Target complexity
Time O(n^2), space O(1) besides the output.
