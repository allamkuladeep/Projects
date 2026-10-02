# Segment tree: point update, range sum

**Medium** · Segment tree — recursive tree over halves of the array: build bottom-up, update one path, query by overlap

## Goal
Build a sum segment tree over an array and support point assignment and inclusive range-sum queries in O(log n).

## Contract
`SegmentTree(nums: List[int])` builds the tree over `nums` (`len(nums) >= 1`).

- `update(i: int, val: int) -> None`: set `nums[i] = val`.
- `query(l: int, r: int) -> int`: `nums[l] + ... + nums[r]`, with `0 <= l <= r < n`.

## Edge cases
- A single-element array.
- Updates that set negative values or repeat the same index.
- Queries of length 1 and of the whole array.

## Examples
`SegmentTree([1, 3, 5, 7, 9])`: `query(1, 3)` → `15`. `update(2, -5)` makes the array `[1, 3, -5, 7, 9]`, so `query(1, 3)` → `5`, `query(0, 4)` → `15`, `query(4, 4)` → `9`.
Output: `[null, 15, null, 5, 15, 9]`.

## Constraints
- `1 <= n <= 1000`, `-10^4 <= nums[i], val <= 10^4`
- At most 600 operations after the constructor.

## Target complexity
Time O(n) build, O(log n) per op; space O(n).
