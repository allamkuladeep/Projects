# Is the graph a DAG?

**Medium** · Fixture group B — Kahn's algorithm as a cycle test

## Goal
Return `True` when the directed graph has no cycle.

## Contract
`is_dag(n: int, edges: List[List[int]]) -> bool`

## Edge cases
- `n = 0` or no edges returns `True`.

## Examples
`n = 3, edges = [[0, 1], [1, 2]]` → `True`.

## Constraints
`0 <= n <= 300`, at most `2n` edges, no self loops.

## Target complexity
Time O(n + m), space O(n + m).
