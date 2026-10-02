# Max area of island

**Easy** · Grid / Graph DFS & Flood Fill — flood fill that returns the component size

## Goal
Return the size of the largest island (4-connected group of `1`s) in a 0/1 grid, or `0` if there is none.
Same component template, but each flood reports how many cells it visited.

## Contract
`max_area_of_island(grid: List[List[int]]) -> int`
- Cells are the integers `0` and `1`. Neighbours are the 4 cells up, down, left and right.

## Edge cases
- No land returns `0`.
- A single land cell has area `1`.

## Examples
`grid = [[0,0,1,0],[1,1,1,0],[0,1,0,0]]` → `5`.
`grid = [[0,0,0]]` → `0`.

## Constraints
- `1 <= rows, cols <= 60`

## Target complexity
Time O(R * C), space O(R * C).
