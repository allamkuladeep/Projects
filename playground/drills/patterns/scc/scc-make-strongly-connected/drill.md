# Fewest edges to make a graph strongly connected

**Hard** · Strongly connected components — condense SCCs into a DAG, then count sources and sinks

## Goal
Return the minimum number of directed edges to add so that the whole graph becomes strongly connected.
Practise SCC condensation: questions about reachability between components become questions about a DAG.

## Contract
`min_edges_to_strongly_connect(n: int, edges: List[List[int]]) -> int`
- Nodes are `0..n-1`; `[u, v]` is a directed edge; self-loops may appear.

## Edge cases
- Already strongly connected (including `n = 1`) returns `0`.
- No edges and `n >= 2` returns `n`.

## Examples
`n = 3, edges = [[0,1],[1,2]]` → `1` (add `2 → 0`).
`n = 4, edges = [[0,1],[2,3]]` → `2`.

## Constraints
- `1 <= n <= 2000`, `0 <= len(edges) <= 4002`

## Target complexity
Time O(V + E), space O(V + E).
