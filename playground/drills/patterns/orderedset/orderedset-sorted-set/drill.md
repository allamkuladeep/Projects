# Ordered set with floor, ceiling and rank

**Medium** · Ordered set via bisect (sorted list) — sorted list + bisect_left / bisect_right / insort

## Goal
Implement an ordered set of integers on top of a sorted Python list using the `bisect` module.
Practise the two bisect boundaries: `bisect_left` counts elements `< x`, `bisect_right` counts elements `<= x`. Every query is one of those plus an index check.

## Contract
```python
class SortedSet:
    def __init__(self) -> None
    def add(self, x: int) -> bool              # True if x was inserted, False if already present
    def discard(self, x: int) -> bool          # True if x was removed, False if absent
    def contains(self, x: int) -> bool
    def floor(self, x: int) -> Optional[int]   # largest element <= x, or None
    def ceiling(self, x: int) -> Optional[int] # smallest element >= x, or None
    def rank(self, x: int) -> int              # number of elements < x
    def count_range(self, lo: int, hi: int) -> int   # elements in [lo, hi]; lo <= hi
```

## Edge cases
- `floor`/`ceiling` with no such element return `None` (including on an empty set).
- `add` of a present value and `discard` of an absent value return `False` and change nothing.
- `x` equal to an element: `floor(x) == ceiling(x) == x`.
- `count_range` with `lo == hi`.

## Examples
`add 5 → True, add 1 → True, add 9 → True, add 5 → False, floor(6) → 5, ceiling(6) → 9, rank(9) → 2, count_range(1, 5) → 2, discard(5) → True, floor(6) → 1`.

On an empty set `floor(3)` and `ceiling(3)` return `None`.

## Constraints
- At most 1000 operations per case
- `-10^9 <= x, lo, hi <= 10^9`

## Target complexity
Time O(log n) for queries and O(n) element shift for add/discard (fast memmove); space O(n).
