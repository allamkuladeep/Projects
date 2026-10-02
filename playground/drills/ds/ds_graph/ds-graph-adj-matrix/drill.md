# Directed graph on an adjacency matrix

**Easy** · Graph representations — an n x n 0/1 matrix: O(1) edge tests, O(n) neighbour scans

## Goal
Store a directed graph in an adjacency matrix and support edge insertion, deletion, lookup and degree queries.

## Contract
`MatrixGraph(n: int)`: vertices `0 .. n-1`, no edges.

- `add_edge(u: int, v: int) -> bool`: add `u -> v`; `False` if it already exists.
- `remove_edge(u: int, v: int) -> bool`: remove `u -> v`; `False` if it did not exist.
- `has_edge(u: int, v: int) -> bool`
- `out_degree(u: int) -> int`: number of edges leaving `u`.
- `in_degree(v: int) -> int`: number of edges entering `v`.
- `neighbors(u: int) -> List[int]`: every `v` with an edge `u -> v`, ascending.

## Edge cases
- Adding an edge twice, removing a missing edge.
- `u -> v` and `v -> u` are independent edges.
- Vertices with no edges (`neighbors` returns `[]`, degrees `0`).
- Never a self-loop (`u != v` in every call).

## Examples
`MatrixGraph(4)`; `add_edge(0,1)`, `add_edge(0,3)`, `add_edge(2,1)` → `true`; `add_edge(0,1)` again → `false`.
`has_edge(0,1)` → `true`, `has_edge(1,0)` → `false`, `out_degree(0)` → `2`, `in_degree(1)` → `2`, `neighbors(0)` → `[1, 3]`.
`remove_edge(2,1)` → `true`, again → `false`, and `in_degree(1)` drops to `1`.
Output: `[null, true, true, true, false, true, false, 2, 2, [1, 3], true, false, 1]`.

## Constraints
- `2 <= n <= 40`, `0 <= u, v < n`, `u != v`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1) edge ops, O(n) neighbors; space O(n^2).
