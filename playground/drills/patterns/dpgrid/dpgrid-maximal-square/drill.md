# Maximal square of 1s

**Medium** · Grid path DP — square side at each corner from three neighbours

## Goal
Return the area of the largest square sub-matrix that contains only `1`s.
Practise a grid DP whose state is "largest square ending here", combining up, left and diagonal.

## Contract
`maximal_square(matrix: List[List[int]]) -> int`

- `matrix` is a non-empty rectangle of `0`/`1` integers.
- Returns side squared (`0` when there is no `1`).

## Edge cases
- All zeros returns `0`.
- All ones returns `min(rows, cols) ** 2`.
- A single row or column returns `0` or `1`.

## Examples
`matrix = [[1,0,1,0,0],[1,0,1,1,1],[1,1,1,1,1],[1,0,0,1,0]]` → `4` (the 2×2 block at rows 1–2, columns 2–3).

`matrix = [[0, 1], [1, 0]]` → `1`.

## Constraints
- `1 <= rows, cols <= 150`
- `matrix[r][c]` is `0` or `1`

## Target complexity
Time O(m * n), space O(n).
