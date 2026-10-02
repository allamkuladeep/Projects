# K-th ancestor queries

**Hard** · Root-to-leaf paths & LCA — the same jump table, used to climb exactly k levels

## Goal
For each query `[node, k]`, return the `k`-th ancestor of `node`, or `-1` if it does not exist.
Same binary-lifting table as the LCA drill, used on its own.

## Contract
`kth_ancestors(parent: List[int], queries: List[List[int]]) -> List[int]`
- Nodes are `0..n-1`; `parent[v] == -1` only for the root.
- The 0-th ancestor of a node is the node itself; the 1st is its parent.

## Edge cases
- `k = 0` returns `node`.
- `k` larger than the node's depth returns `-1` (`k` can be up to `n`).

## Examples
`parent = [-1,0,0,1,1,2], queries = [[3,1],[5,2],[3,3],[0,0]]` → `[1,0,-1,0]`.
`parent = [-1,0], queries = [[1,1],[1,2]]` → `[0,-1]`.

## Constraints
- `1 <= n <= 2000`, `1 <= len(queries) <= 2000`, `0 <= k <= n`

## Target complexity
Time O((n + q) log n), space O(n log n).
