# Eventual safe states

**Medium** · Topological Sort (Kahn / DFS colors) — the same colour DFS, remembering which finished nodes are safe

## Goal
Return, in increasing order, every node from which all paths eventually reach a node with no outgoing edges.
Same three-colour DFS: a node is unsafe exactly when a cycle is reachable from it.

## Contract
`eventual_safe_nodes(graph: List[List[int]]) -> List[int]`
- `graph[u]` lists the nodes `u` points to (`n = len(graph)`). Self-loops make a node unsafe.
- Return the safe nodes sorted ascending.

## Edge cases
- A node with no outgoing edges is safe.
- A node that can reach a cycle is unsafe even if it is not on the cycle.

## Examples
`graph = [[1,2],[2,3],[5],[0],[5],[],[]]` â†’ `[2,4,5,6]`.
`graph = [[1,2,3,4],[1,2],[3,4],[0,4],[]]` â†’ `[4]`.

## Constraints
- `1 <= n <= 2000`, total edges `<= 4002`

## Target complexity
Time O(V + E), space O(V).
