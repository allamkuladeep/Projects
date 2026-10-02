# Count SCCs (Kosaraju)

**Hard** · Strongly connected components — finish order on G, then flood the transpose

## Goal
Return the number of strongly connected components.
Practise Kosaraju's two-pass algorithm, the alternative to Tarjan: finish order on the graph, then DFS on its transpose.

## Contract
`count_scc(n: int, edges: List[List[int]]) -> int`
- Nodes are `0..n-1`; `[u, v]` is a directed edge; self-loops may appear.

## Edge cases
- No edges returns `n`.
- One big cycle returns `1`.

## Examples
`n = 5, edges = [[0,1],[1,2],[2,0],[1,3],[3,4]]` → `3`.
`n = 3, edges = [[0,1],[1,0],[2,2]]` → `2`.

## Constraints
- `1 <= n <= 2000`, `0 <= len(edges) <= 4002`

## Target complexity
Time O(V + E), space O(V + E).
