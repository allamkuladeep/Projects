# Peeking iterator (one-element lookahead)
**Medium** · Iterators & stream processing — cache one value ahead of the consumer
## Goal
Wrap a plain Python iterator over `nums` and add `peek()`, which shows the next value without
consuming it. Practise the lookahead-cache pattern used by merging and parsing iterators.
## Contract
`PeekingIterator(nums: List[int])` must build `iter(nums)` and read from it with `next()`; do not index into `nums`.
- `next() -> Optional[int]` returns the next value and advances, or `None` when exhausted.
- `peek() -> Optional[int]` returns the next value without advancing, or `None` when exhausted.
- `has_next() -> bool` returns whether values remain.
## Edge cases
- Empty `nums`: `has_next()` is `false`; `peek()` and `next()` return `None`.
- Several `peek()` calls in a row return the same value.
- Values may be `0` or negative (do not use the value itself as the "empty" flag).
## Examples
`ops = ["PeekingIterator", "next", "peek", "next", "next", "has_next"]`, `args = [[[1, 2, 3]], [], [], [], [], []]`
→ `[null, 1, 2, 2, 3, false]`.
## Constraints
- At most 1000 ops per case; `0 <= len(nums) <= 1000`, `-1000 <= nums[i] <= 1000`
## Target complexity
Time O(1) per op, space O(1).
