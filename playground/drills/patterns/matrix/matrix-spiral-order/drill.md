# Spiral order

**Medium** · Matrix traversal & in-place transform — layer bounds that shrink after each side

## Goal
Return all values of an `m x n` matrix in clockwise spiral order, starting at the top-left.
Practise the layer-bounds template (`top`, `bottom`, `left`, `right`) used by most matrix walks.

## Contract
`spiral_order(matrix: List[List[int]]) -> List[int]`
- `matrix` is rectangular; `[]` is the empty matrix.

## Edge cases
- Empty matrix returns `[]`.
- A single row or a single column.
- Non-square matrices (more rows than columns, or the reverse).

## Examples
`matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]` → `[1, 2, 3, 6, 9, 8, 7, 4, 5]`.
`matrix = [[7], [8]]` → `[7, 8]`.

## Constraints
- `0 <= m * n <= 10000`, `m, n >= 1` unless the matrix is `[]`
- `-1000 <= matrix[i][j] <= 1000`

## Target complexity
Time O(m * n), space O(1) besides the output.
