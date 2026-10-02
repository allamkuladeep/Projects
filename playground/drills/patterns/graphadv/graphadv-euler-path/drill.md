# Euler path in a directed graph (Hierholzer)

**Hard** · Advanced graph (bipartite, MST, bridges, Euler) — degree check + stack-based Hierholzer

## Goal
Return a walk that uses every directed edge exactly once, or `[]` if none exists.
Practise Hierholzer's algorithm: it splices sub-cycles together automatically through the stack.

## Contract
`euler_path(n: int, edges: List[List[int]]) -> List[int]`
- Nodes are `0..n-1`; `[u, v]` is a directed edge. Parallel edges and self-loops may appear. There is at least one edge.
- Return the `m + 1` nodes of the walk. Any valid Euler path is accepted (a checker verifies it).

## Edge cases
- Degrees that break the rule return `[]`.
- Degrees can be fine while the edges are split into two pieces: return `[]`.
- Self-loops and repeated edges must each be used once.

## Examples
`n = 3, edges = [[0,1],[1,2],[2,0]]` → `[0,1,2,0]` (any rotation of the cycle is also accepted).
`n = 4, edges = [[0,1],[1,2],[1,3]]` → `[]`.

## Constraints
- `1 <= n <= 300`, `1 <= len(edges) <= 2000`

## Target complexity
Time O(V + E), space O(V + E).
