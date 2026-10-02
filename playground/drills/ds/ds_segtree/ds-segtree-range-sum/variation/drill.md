# Segment tree: point update, range minimum

**Medium** · Segment tree — the same tree with `min` as the combine function

## Goal
Swap the combine function: build a range-minimum segment tree with point assignment.

## Contract
`MinSegmentTree(nums: List[int])` (`len(nums) >= 1`).

- `update(i: int, val: int) -> None`: set `nums[i] = val`.
- `query_min(l: int, r: int) -> int`: `min(nums[l..r])`, `0 <= l <= r < n`.

## Edge cases
- Single element; all-equal values; negative values.
- An update that raises the current minimum (the next-smallest must take over).

## Examples
`MinSegmentTree([5, 2, 8, 6])`: `query_min(0, 3)` → `2`. `update(1, 9)` gives `[5, 9, 8, 6]`, so `query_min(0, 3)` → `5` and `query_min(2, 2)` → `8`.
Output: `[null, 2, null, 5, 8]`.

## Constraints
- `1 <= n <= 1000`, `-10^4 <= nums[i], val <= 10^4`
- At most 600 operations after the constructor.

## Target complexity
Time O(n) build, O(log n) per op; space O(n).
