# Travelling salesman tour (Held-Karp)

**Hard** · Bitmask / memoized state DP — DP over (visited set, current city)

## Goal
`dist[i][j]` is the cost of travelling from city `i` to city `j` (not necessarily symmetric). Return the cheapest tour that starts at city `0`, visits every city exactly once, and returns to `0`.
Practise the Held-Karp bitmask DP, which beats trying all `(n - 1)!` orders.

## Contract
`tsp(dist: List[List[int]]) -> int`

- `dist` is `n × n` with `dist[i][i] == 0`; every pair is reachable directly.
- With one city the tour is empty and costs `0`.

## Edge cases
- `n == 1` returns `0`.
- `n == 2` returns `dist[0][1] + dist[1][0]`.
- Asymmetric costs.

## Examples
`dist = [[0,10,15,20],[10,0,35,25],[15,35,0,30],[20,25,30,0]]` → `80` (tour `0 → 1 → 3 → 2 → 0`: `10 + 25 + 30 + 15`).

`dist = [[0, 5], [7, 0]]` → `12`.

## Constraints
- `1 <= n <= 12` (11! orders is too many to try one by one)
- `0 <= dist[i][j] <= 1000`, `dist[i][i] == 0`

## Target complexity
Time O(2^n * n^2), space O(2^n * n).
