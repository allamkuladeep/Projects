# Do four points form a square?
**Medium** · Geometry / grid math — classify a shape by its sorted squared distances
## Goal
Return whether the four points, given in any order, are the corners of a square with positive
area. Practise exact geometry with integer squared distances.
## Contract
`valid_square(p1: List[int], p2: List[int], p3: List[int], p4: List[int]) -> bool`
- The square may be rotated (sides need not be axis-aligned).
## Edge cases
- Repeated points (zero-length side) are not a square.
- Rhombi (equal sides, unequal diagonals) and rectangles are not squares.
## Examples
`p1 = [0, 0], p2 = [1, 1], p3 = [1, 0], p4 = [0, 1]` → `true`.
`p1 = [1, 0], p2 = [-1, 0], p3 = [0, 1], p4 = [0, -1]` → `true` (a square rotated 45°).
## Constraints
- `-10^4 <= x, y <= 10^4`
## Target complexity
Time O(1), space O(1).
