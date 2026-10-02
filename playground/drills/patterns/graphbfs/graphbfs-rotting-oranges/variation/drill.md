# Distance to the nearest zero (01 matrix)

**Medium** · BFS shortest path (unweighted / multi-source) — multi-source BFS that writes distances

## Goal
For every cell, return the distance (in 4-neighbour steps) to the nearest `0`.
Same multi-source BFS, recording the level at which each cell is first reached.

## Contract
`update_matrix(mat: List[List[int]]) -> List[List[int]]`
- Cells are `0` or `1`; at least one cell is `0`. Neighbours are the 4 cells up, down, left and right.

## Edge cases
- A `0` cell has distance `0`.
- A single `0` far from most cells.

## Examples
`mat = [[0,0,0],[0,1,0],[1,1,1]]` → `[[0,0,0],[0,1,0],[1,2,1]]`.
`mat = [[0]]` → `[[0]]`.

## Constraints
- `1 <= rows, cols <= 40`, at least one `0`

## Target complexity
Time O(R * C), space O(R * C).
