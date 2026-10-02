# Edge list to adjacency list

**Easy** · Graph representations — one bucket per vertex, one entry per edge endpoint

## Goal
Convert an edge list into an adjacency list, the input format almost every graph traversal starts from.

## Contract
`edges_to_adj(n: int, edges: List[List[int]], directed: bool) -> List[List[int]]`

- Vertices are `0 .. n-1`; each edge is `[u, v]`.
- Directed: edge `[u, v]` adds `v` to `adj[u]`. Undirected: it adds `v` to `adj[u]` and `u` to `adj[v]`.
- Return a list of length `n` where `adj[u]` is sorted ascending.

## Edge cases
- `n == 0` returns `[]`.
- Isolated vertices get `[]`.
- No self-loops and no duplicate edges (in an undirected graph `[u, v]` and `[v, u]` never both appear).

## Examples
`n = 4, edges = [[0, 2], [2, 1], [0, 1]], directed = false` → `[[1, 2], [0, 2], [0, 1], []]`.
Each undirected edge lands in both endpoints' lists; vertex 3 touches no edge.

`n = 3, edges = [[2, 0], [0, 1], [2, 1]], directed = true` → `[[1], [], [0, 1]]`.

## Constraints
- `0 <= n <= 3000`, `0 <= len(edges) <= 2n`
- `0 <= u, v < n`, `u != v`

## Target complexity
Time O(n + m log m), space O(n + m).
