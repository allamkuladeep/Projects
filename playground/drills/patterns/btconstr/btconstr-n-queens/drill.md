# N-Queens: all board placements

**Hard** · Constraint backtracking (board / string) — row-by-row placement with column and diagonal sets

## Goal
Place `n` queens on an `n x n` board so that no two share a row, column or diagonal. Return every such board.
Practise constraint backtracking: one decision per row, with O(1) conflict checks from three sets.

## Contract
`solve_n_queens(n: int) -> List[List[str]]`
- Each board is a list of `n` strings of length `n`; `"Q"` marks a queen and `"."` an empty square.
- The order of the boards does not matter (row order inside a board does).

## Edge cases
- `n = 1`: one board, `[["Q"]]`.
- `n = 2` and `n = 3`: no solution, `[]`.

## Examples
`n = 4` → `[[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]]`.
`n = 2` → `[]`.

## Constraints
- `1 <= n <= 8`

## Target complexity
Time O(n!), space O(n) besides the output.
