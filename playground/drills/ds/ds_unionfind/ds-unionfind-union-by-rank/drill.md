# Union-Find with union by rank

**Medium** · Union-Find — union by rank plus path compression keeps every tree almost flat

## Goal
Build a disjoint-set structure over `0 .. n-1` that merges sets by rank and compresses paths in `find`.
The roots it reports depend only on the rank rule, so they are checked exactly.

## Contract
`UnionFind(n: int)`: every node starts as its own root with rank `0`.

- `find(x: int) -> int`: the root of `x`'s set (compress the path on the way).
- `union(a: int, b: int) -> bool`: let `ra = find(a)`, `rb = find(b)`. If `ra == rb` return `False`.
  Otherwise the root with the **higher rank** becomes the parent of the other. On a **tie**, `ra` (the root of the first argument) becomes the parent and its rank increases by 1. Return `True`.
- `connected(a: int, b: int) -> bool`
- `rank(x: int) -> int`: the stored rank of node `x` itself (not of its root). Ranks of non-roots never change after they stop being roots.

## Edge cases
- `union(x, x)` and repeated unions of the same pair return `False`.
- `find` on an untouched node returns the node itself.
- Tie-breaking on equal ranks, and unions where the second argument's root has the higher rank.

## Examples
`UnionFind(5)`: `union(1, 0)` → `true` (tie: 1 becomes the root, rank 1). `union(2, 3)` → `true` (2 is the root, rank 1).
`find(0)` → `1`, `rank(1)` → `1`. `union(3, 0)`: roots 2 and 1 both have rank 1, so 2 wins and gets rank 2 → `true`; `find(0)` → `2`.
`union(1, 2)` → `false`, `connected(0, 3)` → `true`, `connected(0, 4)` → `false`, `rank(2)` → `2`.
Output: `[null, true, true, 1, 1, true, 2, false, true, false, 2]`.

## Constraints
- `1 <= n <= 1000`, `0 <= a, b, x < n`
- At most 1500 operations after the constructor.

## Target complexity
Time O(α(n)) amortised per op, space O(n).
