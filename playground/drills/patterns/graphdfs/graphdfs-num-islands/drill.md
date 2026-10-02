# Number of islands

**Medium** · Grid / Graph DFS & Flood Fill — scan + flood fill, one flood per component

## Goal
Count the islands in a grid of `"1"` (land) and `"0"` (water); an island is a 4-connected group of land cells.
Practise the "count connected components" template on an implicit grid graph.

## Contract
`num_islands(grid: List[List[str]]) -> int`
- Cells are the strings `"1"` and `"0"`. Neighbours are the 4 cells up, down, left and right. You may modify `grid`.

## Edge cases
- All water returns `0`.
- All land returns `1`.
- Diagonal land cells are separate islands.

## Examples
`grid = [["1","1","1","1","0"],["1","1","0","1","0"],["1","1","0","0","0"],["0","0","0","0","0"]]` → `1`.
`grid = [["1","1","0","0","0"],["1","1","0","0","0"],["0","0","1","0","0"],["0","0","0","1","1"]]` → `3`.

## Constraints
- `1 <= rows, cols <= 60`

## Target complexity
Time O(R * C), space O(R * C).
