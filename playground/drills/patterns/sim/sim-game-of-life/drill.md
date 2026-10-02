# Game of Life, one step in place
**Medium** · Simulation / game board — two generations packed into one cell value
## Goal
Advance Conway's Game of Life by one generation, modifying `board` in place. The mutated board is
checked; the return value is ignored. Practise in-place simulation with state encoding.
## Contract
`game_of_life(board: List[List[int]]) -> None`
- `1` is live, `0` is dead. Each cell looks at its 8 neighbours (cells outside the board are dead).
- A live cell with 2 or 3 live neighbours lives; otherwise it dies. A dead cell with exactly 3 live neighbours becomes live.
- Every cell updates simultaneously from the current generation. Mutate `board`; do not rebind it.
## Edge cases
- A 1x1 board always ends dead.
- Border and corner cells have fewer neighbours.
- All-dead and all-live boards.
## Examples
`board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]` becomes `[[0,0,0],[1,0,1],[0,1,1],[0,1,0]]`.
`board = [[1,1],[1,0]]` becomes `[[1,1],[1,1]]` (the dead corner has exactly 3 live neighbours).
## Constraints
- `1 <= m, n <= 40`
## Target complexity
Time O(mn), space O(1).
