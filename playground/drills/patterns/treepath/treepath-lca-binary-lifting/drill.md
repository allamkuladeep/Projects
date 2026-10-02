# LCA queries with binary lifting

**Hard** · Root-to-leaf paths & LCA — precompute 2^j ancestors, answer each query in O(log n)

## Goal
A rooted tree is given as a parent array. Answer many lowest-common-ancestor queries quickly.
Practise binary lifting: build the `up[j][v]` jump table once, then answer each query with two O(log n) climbs.

## Contract
`lca_queries(parent: List[int], queries: List[List[int]]) -> List[int]`
- Nodes are `0..n-1`. `parent[v]` is the parent of `v`; exactly one node (the root) has `parent[v] == -1`. The root need not be node 0.
- Each query `[u, v]` asks for the LCA of `u` and `v` (a node is its own ancestor). Return the answers in query order.

## Edge cases
- `u == v` returns `u`.
- One node is an ancestor of the other.
- A single-node tree (`parent = [-1]`).
- The tree may be a long chain (depth close to `n`), so a step-by-step climb per query is slow.

## Examples
`parent = [-1,0,0,1,1,2], queries = [[3,4],[3,5],[4,4],[5,2]]` → `[1,0,4,2]`.
`parent = [-1], queries = [[0,0]]` → `[0]`.

## Constraints
- `1 <= n <= 2000`, `1 <= len(queries) <= 2000`
- `parent` describes one tree

## Target complexity
Time O((n + q) log n), space O(n log n).
