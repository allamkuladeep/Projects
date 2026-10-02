# N-Queens: count the placements

**Hard** · Constraint backtracking (board / string) — the same search with bitmask state

## Goal
Return how many ways `n` queens can be placed on an `n x n` board with no two attacking each other.
The twist: no boards are built, so the column and diagonal sets can become three integers and the free squares of a row one bitmask.

## Contract
`total_n_queens(n: int) -> int`

## Edge cases
- `n = 1` returns `1`.
- `n = 2` and `n = 3` return `0`.

## Examples
`n = 4` → `2`.
`n = 6` → `4`.

## Constraints
- `1 <= n <= 9`

## Target complexity
Time O(n!), space O(n).
