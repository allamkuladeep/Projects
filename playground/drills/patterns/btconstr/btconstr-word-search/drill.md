# Word search on a letter grid

**Medium** · Constraint backtracking (board / string) — grid DFS with in-place visited marks

## Goal
Return whether `word` can be spelled by a path of horizontally or vertically adjacent cells, using each cell at most once.
Practise board backtracking: mark a cell on the way down, unmark it on the way back up.

## Contract
`exist(board: List[List[str]], word: str) -> bool`
- `board` is a non-empty rectangle of single uppercase letters; `word` is non-empty.
- You may modify `board` temporarily, but the result must only depend on the original letters.

## Edge cases
- A one-letter word.
- A word that needs a cell twice (not allowed: `"ABCB"` in the example board).
- A word longer than the number of cells.
- A `1 x 1` board.

## Examples
For `board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]`:
`word = "ABCCED"` → `true`; `word = "SEE"` → `true`; `word = "ABCB"` → `false` (the second `B` would reuse a cell).

## Constraints
- `1 <= rows, cols <= 5`
- `1 <= len(word) <= 7`; letters come from `A`..`E`

## Target complexity
Time O(R * C * 3^L), space O(L) for the recursion.
