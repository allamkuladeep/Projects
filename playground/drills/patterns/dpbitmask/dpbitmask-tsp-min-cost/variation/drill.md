# Shortest Hamiltonian path (any start, any end)

**Hard** · Bitmask / memoized state DP — the Held-Karp table with free endpoints

## Goal
Return the cheapest path that visits every city exactly once, starting and ending anywhere (no return trip).
The twist: every city is a possible start, so seed all singleton masks, and drop the closing edge.

## Contract
`shortest_hamiltonian_path(dist: List[List[int]]) -> int`

- `dist[i][j]` is the directed cost from `i` to `j`; `dist[i][i] == 0`.

## Edge cases
- `n == 1` returns `0`.
- `n == 2` returns `min(dist[0][1], dist[1][0])`.
- Asymmetric costs.

## Examples
`dist = [[0,10,15,20],[10,0,35,25],[15,35,0,30],[20,25,30,0]]` → `50` (path `2 → 0 → 1 → 3`: `15 + 10 + 25`).

`dist = [[0, 5], [7, 0]]` → `5`.

## Constraints
- `1 <= n <= 12`
- `0 <= dist[i][j] <= 1000`, `dist[i][i] == 0`

## Target complexity
Time O(2^n * n^2), space O(2^n * n).
