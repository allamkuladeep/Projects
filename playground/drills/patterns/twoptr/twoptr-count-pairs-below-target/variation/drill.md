# Count pairs with sum in [lo, hi]

**Easy** · Two Pointers (opposite ends) — turn a range count into two "at most" counts

## Goal
Given a sorted list, count the index pairs `i < j` with `lo <= nums[i] + nums[j] <= hi`.
The twist: one two-pointer pass counts pairs with sum `<= x`; the answer is `count(<= hi) - count(<= lo - 1)`.

## Contract
`count_pairs_in_range(nums: List[int], lo: int, hi: int) -> int`

- `nums` is sorted ascending and may contain duplicates and negatives; `lo <= hi`.
- Pairs are counted by index.

## Edge cases
- Empty list or a single element returns `0`.
- A range that contains every pair sum returns `n * (n - 1) // 2`.
- `lo == hi` counts pairs with exactly that sum.

## Examples
`nums = [1, 2, 3, 4], lo = 4, hi = 5` → `3` (the pairs `1+3`, `1+4`, `2+3`).

`nums = [5], lo = 0, hi = 10` → `0`.

## Constraints
- `0 <= len(nums) <= 20000`
- `-10^6 <= nums[i] <= 10^6`, sorted ascending
- `-2 * 10^6 <= lo <= hi <= 2 * 10^6`

## Target complexity
Time O(n), space O(1).
