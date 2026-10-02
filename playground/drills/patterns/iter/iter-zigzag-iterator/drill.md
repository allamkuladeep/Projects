# Zigzag iterator over two lists
**Medium** · Iterators & stream processing — round-robin over a queue of live cursors
## Goal
Return values alternately from `v1` and `v2`; once one list runs out, continue with the other.
Practise round-robin iteration with a queue of cursors.
## Contract
`ZigzagIterator(v1: List[int], v2: List[int])`
- `next() -> Optional[int]` returns the next value in zigzag order, or `None` when exhausted.
- `has_next() -> bool` returns whether values remain.
## Edge cases
- One or both lists empty.
- Lists of very different lengths.
- `next()` after the end returns `None`.
## Examples
`v1 = [1, 2], v2 = [3, 4, 5, 6]`: `next` six times gives `1, 3, 2, 4, 5, 6`, then `has_next()` is `false`.
## Constraints
- At most 1000 ops per case; `0 <= len(v1), len(v2) <= 1000`
## Target complexity
Time O(1) per op, space O(1).
