# Fenwick tree: assign a value, range sum

**Medium** · Fenwick tree (BIT) — range sums as the difference of two prefix sums; assignments become deltas

## Goal
Answer range-sum queries on a mutable array (LeetCode "Range Sum Query - Mutable") with a Fenwick tree.

## Contract
`NumArray(nums: List[int])` (`len(nums) >= 1`).

- `update(i: int, val: int) -> None`: set `nums[i] = val`.
- `sum_range(l: int, r: int) -> int`: `nums[l] + ... + nums[r]`, with `0 <= l <= r < n`.

## Edge cases
- Single-element array.
- Setting an index to the value it already has, or setting it twice in a row.
- Ranges starting at 0 (no left prefix to subtract).

## Examples
`NumArray([1, 3, 5])`: `sum_range(0, 2)` → `9`. `update(1, 2)` gives `[1, 2, 5]`: `sum_range(0, 2)` → `8`, `sum_range(1, 1)` → `2`.
Output: `[null, 9, null, 8, 2]`.

## Constraints
- `1 <= n <= 1000`, `-10^4 <= nums[i], val <= 10^4`
- At most 600 operations after the constructor.

## Target complexity
Time O(n) build, O(log n) per op; space O(n).
