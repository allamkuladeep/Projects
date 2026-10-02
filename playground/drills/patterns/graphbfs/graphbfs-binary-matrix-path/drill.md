# Shortest clear path in a binary matrix

**Medium** · BFS shortest path (unweighted / multi-source) — single-source BFS on an 8-connected grid

## Goal
In an `n x n` grid of `0` (open) and `1` (blocked), return the number of cells on the shortest 8-directional path from the top-left to the bottom-right cell, or `-1`.
Practise BFS for unweighted shortest paths: distance = BFS level.

## Contract
`shortest_path_binary_matrix(grid: List[List[int]]) -> int`
- Moves go to any of the 8 neighbours (including diagonals). The path length counts cells, so a `1 x 1` open grid returns `1`.

## Edge cases
- Start or end blocked returns `-1`.
- `[[0]]` returns `1`.
- No route through the blocked cells returns `-1`.

## Examples
`grid = [[0,1],[1,0]]` → `2`.
`grid = [[0,0,0],[1,1,0],[1,1,0]]` → `4`.

## Constraints
- `1 <= n <= 40`

## Target complexity
Time O(n^2), space O(n^2).
