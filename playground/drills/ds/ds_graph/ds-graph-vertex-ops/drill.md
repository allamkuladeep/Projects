# Undirected adjacency-list graph with vertex removal

**Medium** · Graph representations — vertex → neighbour-set map; deleting a vertex cleans up every incident edge

## Goal
Build a dynamic undirected graph over integer labels that supports adding and removing both vertices and edges.

## Contract
`Graph()`: no vertices, no edges.

- `add_vertex(v: int) -> bool`: `False` if `v` already exists.
- `remove_vertex(v: int) -> bool`: remove `v` and every edge touching it; `False` if `v` does not exist.
- `add_edge(u: int, v: int) -> bool`: add the undirected edge `u - v`. `False` (and no change) if either vertex is missing, `u == v`, or the edge already exists.
- `remove_edge(u: int, v: int) -> bool`: `False` if the edge does not exist (including missing vertices).
- `neighbors(v: int) -> Optional[List[int]]`: neighbours of `v` ascending, or `None` if `v` does not exist.
- `degree(v: int) -> int`: number of neighbours, or `-1` if `v` does not exist.
- `vertex_count() -> int`, `edge_count() -> int`

## Edge cases
- Operations on missing vertices (`False`, `None`, `-1`).
- Self-loop attempts and duplicate edges (`[u, v]` then `[v, u]`).
- Removing a vertex with many edges, then re-adding the same label (it comes back with no edges).
- Negative labels.

## Examples
Add vertices `10, 20, 30` (a second `add_vertex(10)` → `false`), then edges `10-20`, `20-30`, `10-30`; `add_edge(30, 10)` → `false` (same edge).
`degree(30)` → `2`, `neighbors(30)` → `[10, 20]`, `edge_count()` → `3`.
`remove_vertex(20)` → `true` drops edges `10-20` and `20-30`: `neighbors(10)` → `[30]`, `degree(20)` → `-1`, `edge_count()` → `1`, `vertex_count()` → `2`.

## Constraints
- `-1000 <= label <= 1000`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1) edge ops, O(deg) vertex removal (plus sorting in `neighbors`); space O(V + E).
