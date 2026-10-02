# K-th smallest in a sorted matrix

**Medium** · Binary Search in 2D / partition — value binary search with a staircase count

## Goal
In an `n x n` matrix whose rows and columns are sorted ascending, return the `k`-th smallest value (counting duplicates).
Practise combining a 2-D staircase count with binary search on the value range.

## Contract
`kth_smallest(matrix: List[List[int]], k: int) -> int`

- `matrix` is square, `n >= 1`, rows and columns sorted ascending; values may repeat.
- `1 <= k <= n * n`.

## Edge cases
- `1 x 1` matrix.
- `k = 1` (the top-left value) and `k = n * n` (the bottom-right value).
- Many duplicates.

## Examples
`matrix = [[1, 5, 9], [10, 11, 13], [12, 13, 15]], k = 8` → `13`: the sorted values are `1, 5, 9, 10, 11, 12, 13, 13, 15`.

`matrix = [[-5]], k = 1` → `-5`.

## Constraints
- `1 <= n <= 100` (so `n * n <= 10000`)
- `-2 * 10^6 <= matrix[i][j] <= 2 * 10^6`

## Target complexity
Time O(n log R) where R is the value range, space O(1).
