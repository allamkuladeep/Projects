# Articulation points (cut vertices)

**Hard** · Advanced graph (bipartite, MST, bridges, Euler) — Tarjan low-link with the special root rule

## Goal
Return every vertex whose removal (with its edges) increases the number of connected components.
Practise the low-link DFS again, with the two cut-vertex rules (non-root `low[v] >= disc[u]`, root with 2+ children).

## Contract
`articulation_points(n: int, edges: List[List[int]]) -> List[int]`
- Nodes are `0..n-1`; the graph is connected and undirected, with no self-loops or duplicate edges.
- Return the cut vertices in any order.

## Edge cases
- `n = 1` or `n = 2` returns `[]`.
- A path: every inner node is a cut vertex.
- The root of the DFS with one child is not a cut vertex.

## Examples
`n = 5, edges = [[0,1],[1,2],[2,0],[1,3],[3,4]]` → `[1,3]`.
`n = 3, edges = [[0,1],[1,2],[2,0]]` → `[]`.

## Constraints
- `1 <= n <= 2000`, `n - 1 <= len(edges) <= 3000`

## Target complexity
Time O(V + E), space O(V + E).
