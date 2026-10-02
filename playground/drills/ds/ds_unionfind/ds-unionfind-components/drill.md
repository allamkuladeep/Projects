# Component count and sizes with union by size

**Medium** · Union-Find — track sizes at the roots and a live component counter

## Goal
Maintain connected components of `n` nodes under edge insertions, answering how many components exist and how big each one is.
Practise union by size and keeping aggregate data on roots.

## Contract
`ComponentTracker(n: int)`: nodes `0 .. n-1`, each in its own component of size 1.

- `union(a: int, b: int) -> bool`: join the components of `a` and `b`; `False` if they were already the same component.
- `count() -> int`: number of components.
- `size_of(x: int) -> int`: size of the component containing `x`.
- `largest() -> int`: size of the largest component.

Use union by size (smaller tree under the larger root) plus path compression.

## Edge cases
- `union(x, x)` returns `False` and changes nothing.
- `n == 1`.
- Many redundant unions inside one component.

## Examples
`ComponentTracker(6)`: `count()` → `6`. `union(0,1)`, `union(2,3)`, `union(1,3)` → `true` each, leaving `{0,1,2,3}, {4}, {5}`.
`count()` → `3`, `size_of(2)` → `4`, `size_of(5)` → `1`, `largest()` → `4`, `union(0,2)` → `false`, `count()` → `3`.
Output: `[null, 6, true, true, true, 3, 4, 1, 4, false, 3]`.

## Constraints
- `1 <= n <= 1000`, `0 <= a, b, x < n`
- At most 1500 operations after the constructor.

## Target complexity
Time O(α(n)) amortised per op, space O(n).
