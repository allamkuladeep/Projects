# Subsets of a list with duplicates

**Medium** · Subsets / Permutations / Combinations — choose, explore, unchoose with a start index and duplicate skipping

## Goal
Return every distinct subset of `nums`. `nums` may contain duplicates, but the answer must not contain the same subset twice.
Practise the subset template: sort, record each partial path, and at each depth skip a value equal to the one just tried.

## Contract
`subsets_with_dup(nums: List[int]) -> List[List[int]]`
- Subsets are multisets of values: `[1, 2]` and `[2, 1]` are the same subset and must appear once.
- The order of the subsets, and of the values inside each subset, does not matter.
- Include the empty subset.

## Edge cases
- Empty `nums`: the only subset is `[]`, so return `[[]]`.
- All values equal: `n + 1` subsets.
- No duplicates: `2^n` subsets.
- Negative values.

## Examples
`nums = [1, 2, 2]` → `[[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]`.
`[2]` would be produced twice without the skip rule; it appears once.
`nums = [0]` → `[[], [0]]`.

## Constraints
- `0 <= len(nums) <= 10`
- `-10 <= nums[i] <= 10`

## Target complexity
Time O(n * 2^n), space O(n) besides the output.
