# Flatten a nested list iterator (lazy, stack-based)
**Medium** · Iterators & stream processing — a stack of iterators, advanced lazily in has_next
## Goal
Iterate over all integers of an arbitrarily nested list, left to right, without flattening it up
front. Practise a lazy iterator that keeps a stack of positions.
## Contract
`NestedIterator(nested: list)`: `nested` is a list whose elements are integers or (nested) lists.
- `next() -> Optional[int]` returns the next integer, or `None` when exhausted.
- `has_next() -> bool` returns whether integers remain.
## Edge cases
- Empty lists anywhere, including lists that contain only empty lists.
- Deep nesting such as `[[[4]]]`.
- `next()` after the end returns `None`.
## Examples
`ops = ["NestedIterator", "next", "next", "next", "next", "next", "has_next"]`,
`args = [[[[1, 1], 2, [1, 1]]], [], [], [], [], [], []]` → `[null, 1, 1, 2, 1, 1, false]`.
## Constraints
- At most 1000 ops per case; at most 1000 integers, nesting depth at most 6
- `-1000 <= value <= 1000`
## Target complexity
Time O(1) amortized per op, space O(depth).
