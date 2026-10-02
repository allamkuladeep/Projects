# Is the graph bipartite?

**Medium** · Advanced graph (bipartite, MST, bridges, Euler) — BFS 2-colouring; a same-colour edge means an odd cycle

## Goal
Decide whether the nodes can be split into two sets so that every edge goes between the sets.
Practise BFS 2-colouring, restarted for every connected component.

## Contract
`is_bipartite(graph: List[List[int]]) -> bool`
- `graph[u]` lists the neighbours of `u` (`n = len(graph)`). The graph is undirected (`v in graph[u]` iff `u in graph[v]`), with no self-loops or duplicate edges.

## Edge cases
- A graph with no edges is bipartite.
- A disconnected graph is bipartite only if every component is.
- Any odd cycle (a triangle) makes it non-bipartite.

## Examples
`graph = [[1,2,3],[0,2],[0,1,3],[0,2]]` → `False`.
`graph = [[1,3],[0,2],[1,3],[0,2]]` → `True` (sets `{0,2}` and `{1,3}`).

## Constraints
- `1 <= n <= 2000`, total edges `<= 4001`

## Target complexity
Time O(V + E), space O(V).
