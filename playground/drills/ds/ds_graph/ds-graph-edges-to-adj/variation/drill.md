# Adjacency list back to an edge list

**Easy** · Graph representations — every undirected edge appears twice in the lists; emit it once

## Goal
Convert an undirected adjacency list into a canonical edge list.

## Contract
`adj_to_edges(adj: List[List[int]]) -> List[List[int]]`

- `adj[u]` lists the neighbours of `u` in any order; the graph is undirected, so `v in adj[u]` exactly when `u in adj[v]`.
- Return every edge once as `[u, v]` with `u < v`, the whole list sorted ascending (by `u`, then `v`).

## Edge cases
- Empty graph `[]` and graphs with no edges return `[]`.
- Isolated vertices contribute nothing.
- Neighbour lists are not sorted.

## Examples
`adj = [[1, 2], [0, 2], [0, 1], []]` → `[[0, 1], [0, 2], [1, 2]]`.
The triangle 0-1-2 appears six times across the lists; keeping only `u < v` leaves three edges.

## Constraints
- `0 <= len(adj) <= 3000`, at most `2 * len(adj)` edges
- No self-loops, no duplicate edges.

## Target complexity
Time O(n + m log m), space O(m).
