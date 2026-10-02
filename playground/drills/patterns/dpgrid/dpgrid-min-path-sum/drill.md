# Minimum path sum (right / down moves)

**Medium** · Grid path DP — `dp[r][c]` from the cell above and the cell to the left

## Goal
Walk from the top-left to the bottom-right cell moving only right or down. Return the smallest possible sum of the cells on the path (both ends included).
Practise the grid DP recurrence and its one-row space optimisation.

## Contract
`min_path_sum(grid: List[List[int]]) -> int`

- `grid` is a non-empty rectangle of non-negative integers.

## Edge cases
- A single cell returns its value.
- A single row or a single column has exactly one path.
- Cells with value `0`.

## Examples
`grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]` → `7` (path `1 → 3 → 1 → 1 → 1`).

`grid = [[1, 2, 3], [4, 5, 6]]` → `12`.

## Constraints
- `1 <= rows, cols <= 150`
- `0 <= grid[r][c] <= 1000`

## Target complexity
Time O(m * n), space O(n).
