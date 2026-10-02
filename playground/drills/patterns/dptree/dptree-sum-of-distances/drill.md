# Sum of distances in a tree (rerooting)

**Hard** · Tree DP / rerooting — one post-order pass for subtrees, one pre-order pass to move the root

## Goal
An undirected tree has `n` nodes `0..n-1`. For every node `v`, return the sum of the distances (edge counts) from `v` to all other nodes.
Practise rerooting: compute the answer for one root, then shift the root across each edge in O(1) using subtree sizes.

## Contract
`sum_of_distances(n: int, edges: List[List[int]]) -> List[int]`

- `edges` holds `n - 1` pairs `[u, v]` forming a tree, in any order and orientation.
- Returns a list `ans` with `ans[v]` = sum of distances from `v`.

## Edge cases
- `n == 1` returns `[0]`.
- A star (one centre joined to all others).
- A long path (deep recursion if you use recursive DFS).

## Examples
`n = 6, edges = [[0,1],[0,2],[2,3],[2,4],[2,5]]` → `[8, 12, 6, 10, 10, 10]` (from node 0: `1 + 1 + 2 + 2 + 2 = 8`).

`n = 1, edges = []` → `[0]`.

## Constraints
- `1 <= n <= 4000` (a BFS from every node, O(n^2), is too slow)
- `edges.length == n - 1`, `0 <= u, v < n`

## Target complexity
Time O(n), space O(n).
