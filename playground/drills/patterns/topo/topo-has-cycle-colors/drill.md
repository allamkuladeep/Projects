# Detect a cycle in a directed graph (DFS colours)

**Medium** · Topological Sort (Kahn / DFS colors) — white/gray/black DFS; a gray neighbour is a back edge

## Goal
Decide whether a directed graph contains a cycle.
Practise the three-colour DFS: the gray set is exactly the current recursion path, so an edge into it closes a cycle.

## Contract
`has_cycle(n: int, edges: List[List[int]]) -> bool`
- Nodes are `0..n-1`; `[u, v]` is a directed edge `u â†’ v`. Self-loops count as cycles.
- The graph may be disconnected.

## Edge cases
- No edges returns `False`.
- A self-loop `[x, x]` returns `True`.
- Two paths reaching the same node (a diamond) are not a cycle.

## Examples
`n = 3, edges = [[0,1],[1,2],[2,0]]` â†’ `True`.
`n = 3, edges = [[0,1],[1,2],[0,2]]` â†’ `False` (a diamond, not a cycle).

## Constraints
- `1 <= n <= 2000`, `0 <= len(edges) <= 4002`

## Target complexity
Time O(V + E), space O(V).
