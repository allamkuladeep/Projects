# Find with full path compression

**Easy** · Union-Find — after locating the root, point every node on the path directly at it

## Goal
Implement the `find` half of a disjoint-set forest with full path compression, and report the forest it leaves behind.
The exact parent array shows whether every node on each search path was relinked.

## Contract
`compress_paths(parent: List[int], queries: List[int]) -> List[int]`

- `parent` describes a forest on nodes `0 .. n-1`: `parent[i] == i` marks a root, and following parents from any node always reaches a root (no cycles).
- For each `x` in `queries`, in order, run `find(x)` with full path compression: every node on the path from `x` to its root (including `x`, excluding the root) gets `parent[node] = root`.
- Return the parent array after all queries. Nodes that were never on a search path keep their original parent.

## Edge cases
- `n == 0` (empty `parent` and `queries`) returns `[]`.
- Querying a root, or the same node twice, changes nothing the second time.
- Long chains (thousands of nodes deep) and several separate trees.

## Examples
`parent = [0, 0, 1, 2, 3, 5], queries = [3]` → `[0, 0, 0, 0, 3, 5]`.
`find(3)` walks `3 → 2 → 1 → 0`, so 3, 2 and 1 now point at 0. Node 4 hangs below 3 and was not on the path, so it still points at 3.

`parent = [1, 2, 2, 2, 3], queries = [4, 0]` → `[2, 2, 2, 2, 2]`.

## Constraints
- `0 <= n <= 10000`, `0 <= len(queries) <= 10000`, `0 <= queries[i] < n`
- Trees can be up to `n` nodes deep.

## Target complexity
Time O((n + q) α(n)) amortised, space O(1) extra.
