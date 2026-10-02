# Rotate a square matrix 90° in place

**Medium** · Matrix traversal & in-place transform — rotate via transpose + reverse

## Goal
Rotate an `n x n` matrix 90 degrees clockwise, in place. The mutated matrix is what gets checked (the return value is ignored).
Practise composing simple in-place transforms: transpose, then reverse each row.

## Contract
`rotate(matrix: List[List[int]]) -> None`
- Mutate `matrix` in place; do not rebind it to a new list.

## Edge cases
- Empty matrix `[]` stays `[]`.
- `1 x 1` matrix is unchanged.
- Even and odd `n` (odd `n` has a fixed centre cell).

## Examples
`matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]` becomes `[[7, 4, 1], [8, 5, 2], [9, 6, 3]]`.
`matrix = [[1, 2], [3, 4]]` becomes `[[3, 1], [4, 2]]`.

## Constraints
- `0 <= n <= 100`
- `-1000 <= matrix[i][j] <= 1000`

## Target complexity
Time O(n^2), space O(1).
