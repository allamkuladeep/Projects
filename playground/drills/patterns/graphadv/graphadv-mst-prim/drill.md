# Min cost to connect all points (Prim)

**Medium** · Advanced graph (bipartite, MST, bridges, Euler) — dense Prim: grow the tree by the cheapest outside vertex

## Goal
Points are joined by edges costing their Manhattan distance. Return the minimum total cost to connect all points.
Practise Prim's algorithm in its O(n^2) array form, the right choice for a complete graph.

## Contract
`min_cost_connect_points(points: List[List[int]]) -> int`
- The cost between `[x1, y1]` and `[x2, y2]` is `|x1 - x2| + |y1 - y2|`. Points are distinct.

## Edge cases
- A single point costs `0`.
- Collinear points.

## Examples
`points = [[0,0],[2,2],[3,10],[5,2],[7,0]]` → `20`.
`points = [[3,12],[-2,5],[-4,1]]` → `18`.

## Constraints
- `1 <= len(points) <= 300`, `-10^4 <= x, y <= 10^4`

## Target complexity
Time O(n^2), space O(n).
