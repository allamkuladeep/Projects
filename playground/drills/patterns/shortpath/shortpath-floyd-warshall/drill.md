# All-pairs shortest paths (Floyd-Warshall)

**Medium** · Shortest paths beyond Dijkstra — triple loop with the intermediate vertex k outermost

## Goal
Return the matrix of shortest distances between every ordered pair of nodes in a directed graph that may have negative edges but no negative cycle.
Practise Floyd-Warshall: after processing `k`, paths may use intermediates `0..k`.

## Contract
`all_pairs(n: int, edges: List[List[int]]) -> List[List[Optional[int]]]`
- Nodes are `0..n-1`; `[u, v, w]` is a directed edge; parallel edges may appear (use the cheapest). No negative cycle.
- Return an `n x n` matrix with `0` on the diagonal and `None` (JSON `null`) for unreachable pairs.

## Edge cases
- Parallel edges with different weights.
- Unreachable pairs are `None`.
- `n = 1` returns `[[0]]`.

## Examples
`n = 3, edges = [[0,1,3],[1,2,-2],[0,2,4]]` → `[[0,3,1],[null,0,-2],[null,null,0]]`.
`n = 1, edges = []` → `[[0]]`.

## Constraints
- `1 <= n <= 40`, `0 <= len(edges) <= 120`, `-150 <= w <= 150`

## Target complexity
Time O(V^3), space O(V^2).
