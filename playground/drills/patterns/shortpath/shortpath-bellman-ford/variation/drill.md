# Detect a negative cycle

**Medium** · Shortest paths beyond Dijkstra — one extra Bellman-Ford round exposes a negative cycle

## Goal
Decide whether the directed graph has a cycle whose total weight is negative (anywhere, not only reachable from one node).
The Bellman-Ford extra pass: shortest paths stabilise in `n - 1` rounds unless a negative cycle keeps lowering them.

## Contract
`has_negative_cycle(n: int, edges: List[List[int]]) -> bool`
- Nodes are `0..n-1`; `[u, v, w]` is a directed edge.

## Edge cases
- No edges returns `False`.
- A zero-weight cycle is not negative.
- A negative cycle in a part of the graph unreachable from node 0 still counts.

## Examples
`n = 3, edges = [[0,1,1],[1,2,-1],[2,0,-1]]` → `True` (total `-1`).
`n = 3, edges = [[0,1,1],[1,2,-1],[2,0,1]]` → `False`.

## Constraints
- `1 <= n <= 80`, `0 <= len(edges) <= 321`

## Target complexity
Time O(V * E), space O(V).
