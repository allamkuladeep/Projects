# Area covered by two rectangles
**Medium** · Geometry / grid math — inclusion-exclusion with a clamped overlap
## Goal
Two axis-aligned rectangles are given as `[x1, y1, x2, y2]` (bottom-left, top-right). Return the
total area covered by at least one of them. Practise interval overlap on each axis.
## Contract
`union_area(a: List[int], b: List[int]) -> int`
- `x1 <= x2` and `y1 <= y2` for both rectangles; a rectangle may have zero width or height.
## Edge cases
- Disjoint rectangles: the overlap is `0`.
- Touching edges: the overlap is `0`.
- One rectangle inside the other, or identical rectangles.
## Examples
`a = [-3, 0, 3, 4], b = [0, -1, 9, 2]` → `45`. `24 + 27 - 6`; the overlap is `[0, 0, 3, 2]`.
`a = [0, 0, 1, 1], b = [2, 2, 3, 3]` → `2`.
## Constraints
- `-10^4 <= x1 <= x2 <= 10^4`, `-10^4 <= y1 <= y2 <= 10^4`
## Target complexity
Time O(1), space O(1).
