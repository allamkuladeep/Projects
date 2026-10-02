# Topological order

**Medium** · Fixture group B — Kahn's algorithm

## Goal
Return any ordering of the nodes `0..n-1` in which every edge `u -> v` has `u` before `v`.

## Contract
`topo_order(n: int, edges: List[List[int]]) -> List[int]`. Any valid order is accepted.

## Edge cases
- `n = 0` returns `[]`.
- Nodes without edges may appear anywhere.

## Examples
`n = 3, edges = [[0, 1], [1, 2]]` → `[0, 1, 2]`.

## Constraints
`0 <= n <= 300`, at most `2n` edges, the graph is acyclic.

## Target complexity
Time O(n + m), space O(n + m).
