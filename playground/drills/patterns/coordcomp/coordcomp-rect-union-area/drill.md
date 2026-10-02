# Union area of rectangles (compressed grid)

**Hard** · Coordinate compression — compress both axes, then a 2-D difference array

## Goal
Each rectangle is `[x1, y1, x2, y2]` (bottom-left and top-right corners). Return the total area covered by at least one rectangle; overlaps count once.
Practise 2-D compression: the distinct `x` and `y` edges cut the plane into at most `(2n)^2` cells, each fully covered or not.

## Contract
`union_area(rects: List[List[int]]) -> int`
- `x1 < x2` and `y1 < y2` for every rectangle. Return the exact integer area (no modulo).

## Edge cases
- No rectangles returns `0`.
- Disjoint rectangles: the sum of their areas.
- Nested and identical rectangles; rectangles that only share an edge.

## Examples
`rects = [[0, 0, 2, 2], [1, 0, 2, 3], [1, 0, 3, 1]]` → `6`.
`rects = [[0, 0, 1, 1], [2, 2, 3, 3]]` → `2`.

## Constraints
- `0 <= len(rects) <= 60`
- `0 <= x1 < x2 <= 10^6`, `0 <= y1 < y2 <= 10^6`

## Target complexity
Time O(n^2), space O(n^2).
