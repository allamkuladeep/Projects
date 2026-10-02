# Rectangle additions with a 2-D difference array
**Hard** · Difference array & 2-D prefix sums — four corner updates, one 2-D prefix pass
## Goal
Start from an `m x n` grid of zeros. Each update `[r1, c1, r2, c2, v]` adds `v` to every cell of the
inclusive rectangle. Return the final grid. Practise the 2-D difference array.
## Contract
`apply_rect_adds(m: int, n: int, updates: List[List[int]]) -> List[List[int]]`
## Edge cases
- No updates returns all zeros.
- Single-cell rectangles; rectangles touching the last row or column.
- Negative `v`; overlapping rectangles.
## Examples
`m = 3, n = 3, updates = [[0, 0, 1, 1, 1], [1, 1, 2, 2, 2]]` → `[[1, 1, 0], [1, 3, 2], [0, 2, 2]]`.
`m = 2, n = 2, updates = []` → `[[0, 0], [0, 0]]`.
## Constraints
- `1 <= m, n <= 60`, `0 <= len(updates) <= 1200`
- `0 <= r1 <= r2 < m`, `0 <= c1 <= c2 < n`, `-1000 <= v <= 1000`
## Target complexity
Time O(mn + q), space O(mn).
