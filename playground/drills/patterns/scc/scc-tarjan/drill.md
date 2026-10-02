# Strongly connected components (Tarjan)

**Hard** · Strongly connected components — one DFS with low-links and an explicit stack

## Goal
Return the strongly connected components of a directed graph (maximal sets in which every node reaches every other).
Practise Tarjan's algorithm: each component is popped off the stack when its root finishes.

## Contract
`strongly_connected_components(n: int, edges: List[List[int]]) -> List[List[int]]`
- Nodes are `0..n-1`; `[u, v]` is a directed edge; self-loops may appear.
- Return every component as a list of nodes; components and the nodes inside them may be in any order.

## Edge cases
- Isolated nodes are components of size 1.
- A self-loop does not merge anything.
- A DAG has `n` singleton components.

## Examples
`n = 5, edges = [[0,1],[1,2],[2,0],[1,3],[3,4]]` → `[[0,1,2],[3],[4]]`.
`n = 1, edges = []` → `[[0]]`.

## Constraints
- `1 <= n <= 2000`, `0 <= len(edges) <= 4002`

## Target complexity
Time O(V + E), space O(V).
