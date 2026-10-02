# Count pairs with sum below target (sorted array)

**Easy** · Two Pointers (opposite ends) — converge `l` and `r`, counting a whole block of pairs per step

## Goal
Given a list sorted in non-decreasing order, count the index pairs `i < j` with `nums[i] + nums[j] < target`.
Practise the opposite-ends two-pointer template: when the pair at `(l, r)` is small enough, every `j` in `(l, r]` also works with `l`, so you add `r - l` at once.

## Contract
`count_pairs_below(nums: List[int], target: int) -> int`

- `nums` is sorted ascending and may contain duplicates and negatives.
- Pairs are counted by index, so equal values at different indices are different pairs.

## Edge cases
- Empty list or a single element returns `0`.
- All pairs qualify (very large `target`) returns `n * (n - 1) // 2`.
- No pair qualifies (very small `target`) returns `0`.

## Examples
`nums = [-1, 1, 2, 3, 5], target = 4` → `4`.
The pairs are `(-1, 1)`, `(-1, 2)`, `(-1, 3)` and `(1, 2)`; `-1 + 5` and `1 + 3` equal 4, which is not below the target.

`nums = [], target = 0` → `0`.

## Constraints
- `0 <= len(nums) <= 20000`
- `-10^6 <= nums[i] <= 10^6`, sorted ascending
- `-2 * 10^6 <= target <= 2 * 10^6`

## Target complexity
Time O(n), space O(1).
