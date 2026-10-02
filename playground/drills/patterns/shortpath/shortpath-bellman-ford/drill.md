# Single-source shortest paths with negative edges (Bellman-Ford)

**Medium** · Shortest paths beyond Dijkstra — V - 1 rounds of relaxing every edge

## Goal
Return the shortest distance from `src` to every node in a directed graph whose edges may be negative (there is no negative cycle).
Practise Bellman-Ford: after `k` rounds, every shortest path with at most `k` edges is final.

## Contract
`bellman_ford(n: int, edges: List[List[int]], src: int) -> List[Optional[int]]`
- Nodes are `0..n-1`; `[u, v, w]` is a directed edge of weight `w` (possibly negative). No negative cycle exists.
- Return `dist` of length `n`, with `None` (JSON `null`) for unreachable nodes.

## Edge cases
- `dist[src] = 0`.
- A negative edge can make a longer path cheaper.
- Unreachable nodes are `None`, even when they have negative edges among themselves.

## Examples
`n = 4, edges = [[0,1,4],[0,2,5],[1,2,-3],[2,3,4]], src = 0` → `[0,4,1,5]`.
`n = 3, edges = [[1,2,-1]], src = 0` → `[0,null,null]`.

## Constraints
- `1 <= n <= 80`, `0 <= len(edges) <= 320`, `-150 <= w <= 150`

## Target complexity
Time O(V * E), space O(V).
