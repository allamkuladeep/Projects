# Count pairs with a given sum

**Easy** · Hash Map / Set lookup — complement lookup with a value -> count map

## Goal
Count the index pairs `i < j` with `nums[i] + nums[j] == target` (the list is not sorted).
The twist: instead of the first pair, you need all of them, so the map stores counts, not indices.

## Contract
`count_pairs_with_sum(nums: List[int], target: int) -> int`
- Pairs are counted by index, so equal values at different indices are different pairs.

## Edge cases
- Empty list or a single element returns `0`.
- All values equal and `target` twice that value returns `n * (n - 1) // 2`.
- No pair returns `0`.

## Examples
`nums = [1, 5, 7, -1, 5], target = 6` → `3` (1+5, 1+5 with the second 5, and 7+(-1)).
`nums = [1, 1, 1, 1], target = 2` → `6`.

## Constraints
- `0 <= len(nums) <= 20000`
- `|nums[i]| <= max(3, len(nums) // 4)`
- `|target| <= 2 * max(3, len(nums) // 4)`

## Target complexity
Time O(n), space O(n).
