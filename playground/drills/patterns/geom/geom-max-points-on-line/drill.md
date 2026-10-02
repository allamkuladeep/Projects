# Max points on a line (gcd-normalised slopes)
**Hard** · Geometry / grid math — hash exact slopes as gcd-reduced integer pairs
## Goal
Return the largest number of the given distinct points that lie on one straight line. Practise
representing a slope exactly with a reduced `(dx, dy)` pair.
## Contract
`max_points(points: List[List[int]]) -> int`
- All points are distinct.
## Edge cases
- No points returns `0`; one point returns `1`; two points return `2`.
- Vertical and horizontal lines; negative slopes.
## Examples
`points = [[1, 1], [2, 2], [3, 3]]` → `3`.
`points = [[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]` → `4` (`(3,2), (4,1), (2,3), (1,4)` lie on `x + y = 5`).
## Constraints
- `0 <= len(points) <= 120`, points distinct
- `-10^4 <= x, y <= 10^4`
## Target complexity
Time O(n^2 log C), space O(n).
