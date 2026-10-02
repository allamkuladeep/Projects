# City with the fewest neighbours within a threshold

**Medium** · Shortest paths beyond Dijkstra — Floyd-Warshall, then a scan over the distance matrix

## Goal
Return the city with the fewest other cities reachable within distance `threshold`; on a tie return the largest index.
All-pairs distances first, then a simple aggregate over the matrix.

## Contract
`find_the_city(n: int, edges: List[List[int]], threshold: int) -> int`
- Cities are `0..n-1`; `[u, v, w]` is an undirected road of length `w > 0`; pairs are distinct.

## Edge cases
- Isolated cities reach nobody (count 0).
- Ties go to the larger index.

## Examples
`n = 4, edges = [[0,1,3],[1,2,1],[1,3,4],[2,3,1]], threshold = 4` → `3`.
`n = 5, edges = [[0,1,2],[0,4,8],[1,2,3],[1,4,2],[2,3,1],[3,4,1]], threshold = 2` → `0`.

## Constraints
- `2 <= n <= 40`, `1 <= w <= 100`, `1 <= threshold <= 300`

## Target complexity
Time O(V^3), space O(V^2).
