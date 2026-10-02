# Set matrix zeroes in place

**Medium** · Matrix traversal & in-place transform — marker row and marker column

## Goal
For every cell that is `0`, set its entire row and column to `0`, in place and with O(1) extra space. The mutated matrix is what gets checked.
Practise the marker-rows trick: store "this row/column must be zeroed" in the first row and first column.

## Contract
`set_zeroes(matrix: List[List[int]]) -> None`
- Mutate `matrix` in place; zeros created by this operation do not spread further.

## Edge cases
- Empty matrix `[]` stays `[]`.
- No zeros: unchanged.
- Zeros in the first row or first column.
- A single row or a single column.

## Examples
`matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]` becomes `[[1, 0, 1], [0, 0, 0], [1, 0, 1]]`.
`matrix = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]` becomes `[[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]`.

## Constraints
- `0 <= m * n <= 10000`, `m, n >= 1` unless the matrix is `[]`
- `-9 <= matrix[i][j] <= 9`

## Target complexity
Time O(m * n), space O(1).
