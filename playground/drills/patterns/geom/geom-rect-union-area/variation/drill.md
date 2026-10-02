# Intersection rectangle of two rectangles
**Easy** · Geometry / grid math — intersect each axis independently
## Goal
Return the overlap of two axis-aligned rectangles `[x1, y1, x2, y2]` as a rectangle, or `[]` when
they do not overlap with positive area.
## Contract
`intersection(a: List[int], b: List[int]) -> List[int]`
- Return `[max(x1s), max(y1s), min(x2s), min(y2s)]` when both its width and height are positive.
## Edge cases
- Touching edges or corners return `[]`.
- Zero-width rectangles never overlap with positive area.
- Containment returns the inner rectangle.
## Examples
`a = [0, 0, 2, 2], b = [1, 1, 3, 3]` → `[1, 1, 2, 2]`.
`a = [0, 0, 1, 1], b = [1, 0, 2, 1]` → `[]` (they only share an edge).
## Constraints
- `-10^4 <= x1 <= x2 <= 10^4`, `-10^4 <= y1 <= y2 <= 10^4`
## Target complexity
Time O(1), space O(1).
