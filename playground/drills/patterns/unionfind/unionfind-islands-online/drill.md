# Number of islands II (online)

**Hard** · Union-Find (DSU) — add a node, union with neighbours, count successful unions

## Goal
Start with an all-water `m x n` grid. After each land addition in `positions`, report the number of islands.
Practise union-find as an online connectivity structure: components only merge, so each step is nearly O(1).

## Contract
`num_islands2(m: int, n: int, positions: List[List[int]]) -> List[int]`
- Each position `[r, c]` turns that cell into land. Neighbours are the 4 cells up, down, left and right.
- A position may repeat; repeating a land cell leaves the count unchanged.

## Edge cases
- A repeated position.
- One addition can merge up to four islands into one.

## Examples
`m = 3, n = 3, positions = [[0,0],[0,1],[1,2],[2,1]]` â†’ `[1,1,2,3]`.
`m = 1, n = 1, positions = [[0,0]]` â†’ `[1]`.

## Constraints
- `1 <= m, n <= 50`, `1 <= len(positions) <= 2000`

## Target complexity
Time O(k Î±(R*C)), space O(R * C).
