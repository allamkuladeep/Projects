# Fenwick tree: range add, point query

**Medium** · Fenwick tree (BIT) — a BIT over the difference array turns range updates into two point updates

## Goal
Flip the usual roles: make range updates O(log n) and point reads O(log n) by storing a difference array in the Fenwick tree.

## Contract
`RangeAddBIT(nums: List[int])` (`len(nums) >= 1`).

- `range_add(l: int, r: int, delta: int) -> None`: add `delta` to every `nums[i]` with `l <= i <= r`.
- `point_query(i: int) -> int`: the current value of `nums[i]`.

Always `0 <= l <= r < n` and `0 <= i < n`.

## Edge cases
- A range ending at the last index (no `r + 1` slot).
- Length-1 ranges, the whole array, negative deltas.
- Queries before any update return the initial values.

## Examples
`RangeAddBIT([5, 5, 5, 5])`: `point_query(2)` → `5`. `range_add(1, 2, 10)` then `range_add(0, 3, -1)` give `[4, 14, 14, 4]`.
Output: `[null, 5, null, null, 4, 14, 14, 4]`.

## Constraints
- `1 <= n <= 1000`, `-10^4 <= nums[i], delta <= 10^4`
- At most 600 operations after the constructor.

## Target complexity
Time O(log n) per op, space O(n).
