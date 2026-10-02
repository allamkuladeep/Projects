# Search a row- and column-sorted matrix

**Medium** · Binary Search in 2D / partition — staircase walk from the top-right corner

## Goal
Every row is sorted left to right and every column top to bottom, but rows may overlap in value. Return whether `target` is present.
The twist: the flat-index trick no longer works; from the top-right corner each comparison discards a whole row or a whole column.

## Contract
`search_matrix_ii(matrix: List[List[int]], target: int) -> bool`

- `matrix` is `m x n` with `m, n >= 1`; values may repeat.

## Edge cases
- A `1 x 1` matrix.
- A single row or column.
- Duplicate values across rows and columns.
- Target outside the value range.

## Examples
`matrix = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]], target = 5` → `True`.

Same matrix, `target = 15` → `False`.

## Constraints
- `1 <= m * n <= 10000`
- `-2 * 10^6 <= matrix[i][j] <= 2 * 10^6` (generated tests), any int target

## Target complexity
Time O(m + n), space O(1).
