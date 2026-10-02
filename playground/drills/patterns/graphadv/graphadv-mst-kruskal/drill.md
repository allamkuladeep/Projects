# Minimum spanning tree (Kruskal)

**Medium** · Advanced graph (bipartite, MST, bridges, Euler) — sorted edges + union-find; skip edges that close a cycle

## Goal
Return the indices of the edges of a minimum spanning tree of a connected weighted undirected graph.
Practise Kruskal's algorithm: greedy by weight, with union-find rejecting cycle edges.

## Contract
`mst_edges(n: int, edges: List[List[int]]) -> List[int]`
- Nodes are `0..n-1`; `edges[i] = [u, v, w]` is undirected. The graph is connected, with no self-loops or duplicate pairs.
- Return `n - 1` distinct indices into `edges`, in any order. Any minimum spanning tree is accepted (ties make several possible).

## Edge cases
- `n = 1` returns `[]`.
- Equal weights give several valid trees.

## Examples
`n = 4, edges = [[0,1,1],[1,2,2],[2,3,1],[0,3,4],[0,2,3]]` → `[0,2,1]` (total weight 4).
`n = 1, edges = []` → `[]`.

## Constraints
- `1 <= n <= 1000`, `n - 1 <= len(edges) <= 3000`, `1 <= w <= 1000`

## Target complexity
Time O(E log E), space O(V + E).
