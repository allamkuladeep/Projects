# Find with path halving

**Easy** · Union-Find — one-pass compression: every node on the path skips to its grandparent

## Goal
Implement `find` with path halving instead of full compression, and report the forest it leaves behind.
Halving needs no second pass and no recursion, and keeps the same amortised bound.

## Contract
`halve_paths(parent: List[int], queries: List[int]) -> List[int]`

- `parent` is a forest on nodes `0 .. n-1` (`parent[i] == i` marks a root, no cycles).
- For each `x` in `queries`, in order: while `parent[x] != x`, set `parent[x] = parent[parent[x]]`, then `x = parent[x]`.
- Return the parent array after all queries.

## Edge cases
- `n == 0` returns `[]`.
- A query on a root or a direct child of a root changes nothing.
- Long chains and several separate trees.

## Examples
`parent = [0, 0, 1, 2, 3, 4], queries = [5]` → `[0, 0, 1, 1, 3, 3]`.
5 is relinked to its grandparent 3 and the walk jumps to 3; 3 is relinked to 1 and the walk jumps to 1; 1 already points at the root 0.

## Constraints
- `0 <= n <= 10000`, `0 <= len(queries) <= 10000`, `0 <= queries[i] < n`

## Target complexity
Time O((n + q) α(n)) amortised, space O(1) extra.
