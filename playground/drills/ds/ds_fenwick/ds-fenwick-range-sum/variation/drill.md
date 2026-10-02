# Count inversions with a Fenwick tree

**Medium** · Fenwick tree (BIT) — a BIT over value ranks counts how many earlier elements are larger

## Goal
Count pairs `i < j` with `nums[i] > nums[j]` in O(n log n) using a Fenwick tree as a running frequency table.

## Contract
`count_inversions(nums: List[int]) -> int`

## Edge cases
- Empty list or one element returns `0`.
- Duplicates: equal values are **not** an inversion.
- Already sorted (`0`) and reverse sorted (`n * (n - 1) // 2`).
- Negative values and values up to `10^9` (compress them to ranks first).

## Examples
`nums = [3, 1, 2, 5, 4]` → `3`: the inverted pairs are `(3, 1)`, `(3, 2)` and `(5, 4)`.

`nums = [2, 2, 1]` → `2`: both 2s are greater than the later 1, but the 2s do not invert each other.

## Constraints
- `0 <= len(nums) <= 5000`, `-10^9 <= nums[i] <= 10^9`

## Target complexity
Time O(n log n), space O(n).
