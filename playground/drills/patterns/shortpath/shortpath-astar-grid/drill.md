# A* shortest path on a grid

**Hard** · Shortest paths beyond Dijkstra — Dijkstra ordered by g + admissible heuristic

## Goal
Return a shortest 4-directional path of open cells from `start` to `goal`, or `[]` if the goal is unreachable.
Practise A*: Dijkstra with a heuristic that steers the search toward the goal. Many shortest paths can exist, so a checker verifies yours.

## Contract
`astar_path(grid: List[List[int]], start: List[int], goal: List[int]) -> List[List[int]]`
- `grid[r][c]` is `0` (open) or `1` (wall). `start` and `goal` are open cells `[r, c]`.
- Return the cells of one shortest path as `[r, c]` pairs, from `start` to `goal` inclusive. Any shortest path is accepted.

## Edge cases
- `start == goal` returns `[start]`.
- Unreachable goal returns `[]`.
- The straight-line direction can be a dead end.

## Examples
`grid = [[0,0,0],[1,1,0],[0,0,0]], start = [0,0], goal = [2,0]` → `[[0,0],[0,1],[0,2],[1,2],[2,2],[2,1],[2,0]]`.
`grid = [[0,1],[1,0]], start = [0,0], goal = [1,1]` → `[]`.

## Constraints
- `1 <= rows, cols <= 60`

## Target complexity
Time O(R C log(R C)), space O(R * C).
