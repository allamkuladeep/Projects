# Diagonal zigzag order

**Medium** · Matrix traversal & in-place transform — walk anti-diagonals `r + c = d`, alternating direction

## Goal
Return all values of an `m x n` matrix in diagonal zigzag order: the first diagonal goes up-right, the next down-left, and so on.
The twist: instead of layer bounds, index the cells by diagonal number `d = r + c`.

## Contract
`diagonal_order(matrix: List[List[int]]) -> List[int]`
- Even `d`: read from bottom-left to top-right (row decreasing). Odd `d`: top-right to bottom-left (row increasing).

## Edge cases
- Empty matrix returns `[]`.
- A single row or a single column (the output is that row or column in order).
- Non-square matrices.

## Examples
`matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]` → `[1, 2, 4, 7, 5, 3, 6, 8, 9]`.
`matrix = [[1, 2], [3, 4]]` → `[1, 2, 3, 4]`.

## Constraints
- `0 <= m * n <= 10000`, `m, n >= 1` unless the matrix is `[]`
- `-1000 <= matrix[i][j] <= 1000`

## Target complexity
Time O(m * n), space O(1) besides the output.
