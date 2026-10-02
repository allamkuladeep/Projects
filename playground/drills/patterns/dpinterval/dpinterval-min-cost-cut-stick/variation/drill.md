# Minimum score triangulation of a polygon

**Medium** · Interval / partition DP — the same range table on polygon vertices

## Goal
A convex polygon has vertex values `values` in clockwise order. Triangulate it; a triangle scores the product of its three vertex values. Return the minimum total score.
The twist: the "range" is the polygon edge `(i, j)` and the choice is the apex `k` of the triangle on that edge.

## Contract
`min_score_triangulation(values: List[int]) -> int`

- A triangulation of an n-gon has exactly `n - 2` triangles.

## Edge cases
- A triangle (`n == 3`) returns the product of its three values.
- Vertices with value `1`.
- Large values (products up to 10^6 per triangle).

## Examples
`values = [1, 2, 3]` → `6`.

`values = [3, 7, 4, 5]` → `144` (triangles `3·4·5` and `3·4·7`).

## Constraints
- `3 <= len(values) <= 60`
- `1 <= values[i] <= 100`

## Target complexity
Time O(n^3), space O(n^2).
