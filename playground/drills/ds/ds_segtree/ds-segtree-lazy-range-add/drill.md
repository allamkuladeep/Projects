# Lazy segment tree: range add, range sum

**Hard** · Segment tree — lazy tags postpone a range update until a query or update needs to look inside a node

## Goal
Support adding a value to every element in a range and querying range sums, both in O(log n), using lazy propagation.

## Contract
`LazySegmentTree(nums: List[int])` (`len(nums) >= 1`).

- `range_add(l: int, r: int, delta: int) -> None`: add `delta` to every `nums[i]` with `l <= i <= r`.
- `range_sum(l: int, r: int) -> int`: `nums[l] + ... + nums[r]`.

Always `0 <= l <= r < n`.

## Edge cases
- Single-element arrays and length-1 ranges.
- Overlapping and nested range adds, negative deltas.
- A query that starts inside a node carrying a pending tag.

## Examples
`LazySegmentTree([1, 2, 3, 4, 5])`: `range_sum(0, 4)` → `15`.
`range_add(1, 3, 10)` gives `[1, 12, 13, 14, 5]`, so `range_sum(0, 4)` → `45` and `range_sum(2, 2)` → `13`.
`range_add(0, 2, -1)` gives `[0, 11, 12, 14, 5]`, so `range_sum(0, 1)` → `11` and `range_sum(3, 4)` → `19`.
Output: `[null, 15, null, 45, 13, null, 11, 19]`.

## Constraints
- `1 <= n <= 1000`, `-10^4 <= nums[i], delta <= 10^4`
- At most 600 operations after the constructor.

## Target complexity
Time O(n) build, O(log n) per op; space O(n).
