# Farthest node distance from every node (rerooting)

**Hard** · Tree DP / rerooting — combine the best downward height with the best "upward" path

## Goal
For every node `v` of an undirected tree, return the largest distance from `v` to any node (its eccentricity).
The twist: rerooting a maximum needs the top two child heights, so the parent can pass the best height that avoids the child.

## Contract
`farthest_distances(n: int, edges: List[List[int]]) -> List[int]`

- `edges` holds `n - 1` pairs forming a tree; `ans[v]` = max distance from `v`.

## Edge cases
- `n == 1` returns `[0]`.
- A star: the centre has `1`, every leaf `2`.
- A long path.

## Examples
`n = 6, edges = [[0,1],[0,2],[2,3],[2,4],[2,5]]` → `[2, 3, 2, 3, 3, 3]` (node 1 reaches node 3 via `1-0-2-3`).

`n = 1, edges = []` → `[0]`.

## Constraints
- `1 <= n <= 4000`
- `edges.length == n - 1`, `0 <= u, v < n`

## Target complexity
Time O(n), space O(n).
