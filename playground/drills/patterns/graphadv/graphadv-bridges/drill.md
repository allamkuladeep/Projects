# Critical connections (bridges)

**Hard** · Advanced graph (bipartite, MST, bridges, Euler) — Tarjan low-link: low[v] > disc[u] marks a bridge

## Goal
Return every edge whose removal disconnects the graph.
Practise Tarjan's low-link DFS: a subtree that cannot climb above `u` without the tree edge depends on that edge.

## Contract
`critical_connections(n: int, connections: List[List[int]]) -> List[List[int]]`
- Nodes are `0..n-1`; the graph is connected and undirected, with no self-loops or duplicate edges.
- Return the bridges in any order, each as `[u, v]` in either orientation.

## Edge cases
- A tree: every edge is a bridge.
- A single cycle: no bridges.
- `n = 1` returns `[]`.

## Examples
`n = 4, connections = [[0,1],[1,2],[2,0],[1,3]]` → `[[1,3]]`.
`n = 3, connections = [[0,1],[1,2],[2,0]]` → `[]`.

## Constraints
- `1 <= n <= 2000`, `n - 1 <= len(connections) <= 3000`

## Target complexity
Time O(V + E), space O(V + E).
