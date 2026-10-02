# Minimum obstacles to remove (0-1 BFS)

**Hard** · Shortest paths beyond Dijkstra — deque instead of a heap when weights are 0 or 1

## Goal
Move from the top-left to the bottom-right cell (4 directions). Free cells are `0`, obstacles `1`; return the minimum number of obstacles you must remove.
Practise 0-1 BFS: a deque gives Dijkstra's order without a heap when every weight is 0 or 1.

## Contract
`minimum_obstacles(grid: List[List[int]]) -> int`
- `grid[0][0]` and the bottom-right cell are always `0`. Neighbours are the 4 cells up, down, left and right.

## Edge cases
- A `1 x 1` grid returns `0`.
- A free route around the obstacles returns `0`.

## Examples
`grid = [[0,1,1],[1,1,0],[1,1,0]]` → `2`.
`grid = [[0,1,0,0,0],[0,1,0,1,0],[0,0,0,1,0]]` → `0`.

## Constraints
- `1 <= rows, cols <= 60`

## Target complexity
Time O(R * C), space O(R * C).
