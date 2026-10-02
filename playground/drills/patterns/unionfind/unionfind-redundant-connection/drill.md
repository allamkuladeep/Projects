# Redundant connection (undirected cycle via DSU)

**Medium** · Union-Find (DSU) — an edge inside one component closes a cycle

## Goal
A tree on nodes `1..n` got one extra edge. Return the edge that can be removed to leave a tree; if several qualify, return the one that appears last in `edges`.
Practise undirected cycle detection with union-find: an edge whose endpoints already share a root is redundant.

## Contract
`find_redundant_connection(edges: List[List[int]]) -> List[int]`
- `len(edges) == n`, nodes are `1..n`, each edge is `[u, v]` with `u < v`, no duplicates.
- Return the edge exactly as it appears in `edges`.

## Edge cases
- The cycle may be a triangle or span every node.
- The redundant edge can be anywhere in the list, including first (then a later edge closes the cycle instead).

## Examples
`edges = [[1,2],[1,3],[2,3]]` â†’ `[2,3]`.
`edges = [[1,2],[2,3],[3,4],[1,4],[1,5]]` â†’ `[1,4]`.

## Constraints
- `3 <= n <= 2000`

## Target complexity
Time O(n Î±(n)), space O(n).
