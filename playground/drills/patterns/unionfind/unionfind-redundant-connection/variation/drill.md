# Graph valid tree

**Medium** · Union-Find (DSU) — edge count + DSU cycle check

## Goal
Decide whether the undirected graph on `0..n-1` is a single tree (connected and acyclic).
Same DSU cycle test, plus the counting argument `edges == n - 1`.

## Contract
`valid_tree(n: int, edges: List[List[int]]) -> bool`
- No self-loops and no duplicate edges.

## Edge cases
- `n = 1` with no edges is a tree.
- `n - 1` edges that contain a cycle leave the graph disconnected: not a tree.

## Examples
`n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]` â†’ `True`.
`n = 5, edges = [[0,1],[1,2],[2,3],[1,3],[1,4]]` â†’ `False`.

## Constraints
- `1 <= n <= 2000`

## Target complexity
Time O(n Î±(n)), space O(n).
