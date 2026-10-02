# Path with maximum probability

**Medium** · Dijkstra / weighted shortest path — Dijkstra with a max-heap over multiplied probabilities

## Goal
Return the highest success probability of any path from `start` to `end` in an undirected graph (the product of the edge probabilities), or `0` if no path exists.
Same lazy-deletion heap; the "distance" is a product that only shrinks along a path.

## Contract
`max_probability(n: int, edges: List[List[int]], succ_prob: List[float], start: int, end: int) -> float`
- Nodes are `0..n-1`; `edges[i] = [a, b]` is undirected with probability `succ_prob[i]`.
- Answers within `1e-6` are accepted.

## Edge cases
- No path returns `0.0`.
- A two-edge path can beat a direct edge.

## Examples
`n = 3, edges = [[0,1],[1,2],[0,2]], succ_prob = [0.5,0.5,0.2], start = 0, end = 2` â†’ `0.25`.
`n = 3, edges = [[0,1]], succ_prob = [0.5], start = 0, end = 2` â†’ `0.0`.

## Constraints
- `2 <= n <= 300`, `0 <= len(edges) <= 900`, `0 <= succ_prob[i] <= 1`, `start != end`

## Target complexity
Time O(E log V), space O(V + E).
