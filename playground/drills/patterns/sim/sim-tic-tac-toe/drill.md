# Tic-tac-toe winner in O(1) per move
**Medium** · Simulation / game board — line counters instead of board scans
## Goal
Players 1 and 2 take turns placing marks on an `n x n` board. After each move report whether it
won the game. Practise replacing board scans with running per-line counters.
## Contract
`TicTacToe(n: int)` creates an empty `n x n` board.
- `move(row: int, col: int, player: int) -> int` places `player`'s mark (`player` is 1 or 2) and returns `player` if that move completes a full row, column or diagonal of their marks, else `0`.
- Moves are always on empty cells, and no moves follow a winning move.
## Edge cases
- `n = 1`: the first move wins.
- Wins on the anti-diagonal (`row + col == n - 1`).
- Draws: every move returns `0`.
## Examples
`n = 3`, moves `(0,0,1), (0,2,2), (2,2,1), (1,1,2), (2,0,1), (1,0,2), (2,1,1)` → `0, 0, 0, 0, 0, 0, 1`.
Player 1 completes row 2 with the last move.
## Constraints
- `1 <= n <= 40`; at most 1000 ops per case
## Target complexity
Time O(1) per move, space O(n).
