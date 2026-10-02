# Submatrix sums with a 2-D prefix table
**Medium** · Difference array & 2-D prefix sums — inclusion-exclusion over a padded prefix table
## Goal
Answer each query `[r1, c1, r2, c2]` with the sum of `matrix[r][c]` for `r1 <= r <= r2`,
`c1 <= c <= c2`. Practise building a 2-D prefix table once and answering each query in O(1).
## Contract
`submatrix_sums(matrix: List[List[int]], queries: List[List[int]]) -> List[int]`
- One sum per query, in order. Bounds are inclusive.
## Edge cases
- A 1x1 matrix; single-cell queries.
- Queries touching row 0 or column 0 (the padding row/column handles them).
- Negative values.
- No queries returns `[]`.
## Examples
The 5x5 matrix `[[3,0,1,4,2],[5,6,3,2,1],[1,2,0,1,5],[4,1,0,1,7],[1,0,3,0,5]]` with queries
`[[2,1,4,3],[1,1,2,2],[1,2,2,4]]` → `[8, 11, 12]`.
`matrix = [[5]], queries = [[0, 0, 0, 0]]` → `[5]`.
## Constraints
- `1 <= m, n <= 60`, `0 <= len(queries) <= 1200`
- `-1000 <= matrix[r][c] <= 1000`; `0 <= r1 <= r2 < m`, `0 <= c1 <= c2 < n`
## Target complexity
Time O(mn + q), space O(mn).
