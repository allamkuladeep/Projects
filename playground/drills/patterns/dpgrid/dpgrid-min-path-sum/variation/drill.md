# Unique paths with obstacles

**Medium** · Grid path DP — count paths instead of minimising a cost

## Goal
Count right/down paths from the top-left to the bottom-right cell that avoid obstacle cells (`1`), modulo `10^9 + 7`.
The twist: the same one-row DP adds the two predecessors, and an obstacle forces its cell to `0`.

## Contract
`unique_paths_with_obstacles(grid: List[List[int]]) -> int`

- `0` is free, `1` is an obstacle. A blocked start or end gives `0`.
- Returns the count modulo `1_000_000_007`.

## Edge cases
- Start or end cell blocked returns `0`.
- A single free cell returns `1`.
- A full wall of obstacles across the grid returns `0`.

## Examples
`grid = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]` → `2` (around the centre obstacle either way).

`grid = [[0, 1], [0, 0]]` → `1`.

## Constraints
- `1 <= rows, cols <= 150`
- `grid[r][c]` is `0` or `1`

## Target complexity
Time O(m * n), space O(n).
