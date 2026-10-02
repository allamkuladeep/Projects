# Surrounded regions

**Medium** · Grid / Graph DFS & Flood Fill — flood from the border to find what must NOT be captured

## Goal
Capture every region of `"O"` that is completely surrounded by `"X"`: flip those cells to `"X"`. Regions touching the border survive.
Practise the multi-start flood fill from the boundary (the same idea as Pacific/Atlantic and enclaves).

## Contract
`solve(board: List[List[str]]) -> None`
- Modify `board` in place; the return value is ignored and `board` is compared afterwards. Neighbours are the 4 cells up, down, left and right.

## Edge cases
- A board with only one row or column: nothing can be captured.
- An `O` region touching the border through a long path survives.
- No `O` cells at all.

## Examples
`board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]` → `[["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]`.
`board = [["X"]]` → `[["X"]]`.

## Constraints
- `1 <= rows, cols <= 50`

## Target complexity
Time O(R * C), space O(R * C).
