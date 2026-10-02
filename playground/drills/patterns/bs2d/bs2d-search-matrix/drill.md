# Search a row-major sorted matrix

**Medium** · Binary Search in 2D / partition — binary search over a virtual flat index

## Goal
Each row of `matrix` is sorted ascending and the first value of every row is greater than the last value of the previous row. Return whether `target` is present.
Practise treating a 2-D grid as a flat sorted array: map index `i` to `(i // n, i % n)` and run ordinary binary search.

## Contract
`search_matrix(matrix: List[List[int]], target: int) -> bool`

- `matrix` is `m x n` with `m, n >= 1`.

## Edge cases
- A `1 x 1` matrix.
- A single row or a single column.
- Target smaller than the first value or larger than the last.
- Target between the last value of one row and the first of the next.

## Examples
`matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], target = 3` → `True`.

Same matrix, `target = 13` → `False`.

## Constraints
- `1 <= m * n <= 10000`
- `-10^9 <= matrix[i][j], target <= 10^9`

## Target complexity
Time O(log(m n)), space O(1).
