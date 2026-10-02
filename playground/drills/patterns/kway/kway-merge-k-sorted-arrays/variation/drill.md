# Kth smallest element in a sorted matrix

**Medium** · K-way merge / scheduling with heap — merge the rows, stop at the k-th pop

## Goal
In an `n x n` matrix whose rows and columns are each sorted ascending, return the `k`-th smallest value (counting duplicates).
The twist: you do not need the whole merge. Treat every row as a sorted list, merge with a heap of row heads, and stop after `k` pops.

## Contract
`kth_smallest(matrix: List[List[int]], k: int) -> int`
- `matrix` is square, `n >= 1`; every row and every column is sorted ascending.
- `1 <= k <= n * n`.

## Edge cases
- `1 x 1` matrix.
- `k = 1` (the top-left value) and `k = n * n` (the bottom-right value).
- Repeated values.
- Negative values.

## Examples
`matrix = [[1, 5, 9], [10, 11, 13], [12, 13, 15]], k = 8` → `13` (sorted: 1, 5, 9, 10, 11, 12, 13, 13, 15).
`matrix = [[-5]], k = 1` → `-5`.

## Constraints
- `1 <= n <= 100`
- `-10^9 <= matrix[i][j] <= 10^9`

## Target complexity
Time O(k log n), space O(n).
