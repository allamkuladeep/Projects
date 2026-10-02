# Game of Life on a torus (wrap-around edges)
**Medium** · Simulation / game board — modular neighbour indices
## Goal
Advance the Game of Life by one generation in place, but the board wraps around: the row above
row 0 is the last row, and the column left of column 0 is the last column.
The twist: neighbours come from `(r + dr) % m` and `(c + dc) % n` instead of being clipped.
## Contract
`game_of_life_torus(board: List[List[int]]) -> None`
- Same rules as the classic game; mutate `board`, the return value is ignored.
## Edge cases
- Patterns crossing an edge (a blinker on column 0).
- On a 3x3 torus every other cell is a neighbour.
## Examples
A vertical blinker on column 0 of a 5x5 torus becomes horizontal across columns 4, 0 and 1 of row 2:
`[[0,0,0,0,0],[1,0,0,0,0],[1,0,0,0,0],[1,0,0,0,0],[0,0,0,0,0]]` becomes
`[[0,0,0,0,0],[0,0,0,0,0],[1,1,0,0,1],[0,0,0,0,0],[0,0,0,0,0]]`.
## Constraints
- `3 <= m, n <= 40`
## Target complexity
Time O(mn), space O(1).
