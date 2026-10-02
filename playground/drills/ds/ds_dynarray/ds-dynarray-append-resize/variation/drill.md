# Growable array with 1.5x growth and reserve

**Easy** · Dynamic array — a different growth factor plus explicit pre-allocation

## Goal
Same backing-list technique as the main drill, with two twists: the array grows by about 1.5x instead of 2x, and callers can pre-allocate with `reserve(n)`.

## Contract
`class GrowableArray`
- `GrowableArray()` starts with `capacity() == 1`, `size() == 0`.
- `append(x: int) -> None`: if `size == capacity`, the new capacity is `capacity + max(1, capacity // 2)`; then store `x`.
- `reserve(n: int) -> None`: if `n > capacity`, resize to exactly `n` (keeping the items); otherwise do nothing.
- `get(i: int) -> Optional[int]`: value at `0 <= i < size`, else `None`.
- `size() -> int`, `capacity() -> int`.

## Edge cases
- `reserve(0)` or any `n <= capacity` changes nothing.
- `get` outside `[0, size)` (including `-1`) returns `None`.
- Growth sequence from 1 with no reserve: 1, 2, 3, 4, 6, 9, 13, 19, ...

## Examples
`["GrowableArray","append","append","append","capacity","reserve","capacity","append","capacity","get"]`
with args `[[],[1],[2],[3],[],[10],[],[4],[],[3]]` → `[null,null,null,null,3,null,10,null,10,4]`.
Capacity goes 1 → 2 → 3, then `reserve(10)` jumps to 10.

## Constraints
- At most 1000 operations.
- `-10^9 <= x <= 10^9`, `0 <= n <= 2005`, `-1 <= i <= size + 1`.

## Target complexity
O(1) amortised append; O(capacity) space.
