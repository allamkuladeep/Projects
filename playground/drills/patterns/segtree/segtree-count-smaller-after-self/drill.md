# Count smaller numbers after self (Fenwick)

**Hard** · Segment Tree / Fenwick (BIT) — right-to-left scan over a Fenwick tree of value ranks

## Goal
For every index `i`, count how many values to the right of `i` are strictly smaller than `nums[i]`.
Practise applying a Fenwick tree to a counting problem: compress values to ranks, then each index is one prefix query and one point update.

## Contract
`count_smaller(nums: List[int]) -> List[int]`
- Return a list `counts` with `counts[i] = |{ j > i : nums[j] < nums[i] }|`.

## Edge cases
- One value: `[0]`.
- Equal values do not count (strictly smaller).
- Sorted ascending input: all zeros.
- Negative values.

## Examples
`nums = [5, 2, 6, 1]` → `[2, 1, 1, 0]` (right of 5 are 2 and 1; right of 2 is 1; right of 6 is 1).
`nums = [-1, -1]` → `[0, 0]`.

## Constraints
- `1 <= len(nums) <= 2500`
- `-10^4 <= nums[i] <= 10^4`

## Target complexity
Time O(n log n), space O(n).
