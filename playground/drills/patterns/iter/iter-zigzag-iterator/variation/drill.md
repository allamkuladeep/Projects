# Cyclic iterator over k lists
**Medium** · Iterators & stream processing — round-robin over any number of cursors
## Goal
Return values from `k` lists in round-robin order: the first value of each list, then the second
of each, and so on, skipping lists that have run out.
The twist: generalise the two-list zigzag to `k` lists without special cases.
## Contract
`CyclicIterator(vectors: List[List[int]])`
- `next() -> Optional[int]` returns the next value, or `None` when exhausted.
- `has_next() -> bool` returns whether values remain.
## Edge cases
- Empty lists among the inputs; all lists empty.
- `next()` after the end returns `None`.
## Examples
`vectors = [[1, 2, 3], [4, 5, 6, 7], [8, 9]]` → `1, 4, 8, 2, 5, 9, 3, 6, 7`.
## Constraints
- At most 1000 ops per case; `0 <= k <= 20`, at most 1000 values in total
## Target complexity
Time O(1) per op, space O(k).
