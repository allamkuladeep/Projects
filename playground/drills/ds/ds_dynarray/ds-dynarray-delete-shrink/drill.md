# Dynamic array: delete at index and shrink

**Medium** · Dynamic array — shift left on delete, halve when a quarter full

## Goal
Add removal to the doubling array and give memory back. Practise shifting a suffix left and the quarter-full shrink rule that keeps both append and delete amortised O(1) at the ends.

## Contract
`class DynArray`
- `DynArray()`: capacity 1, size 0.
- `append(x: int) -> None`: double the capacity when full, then store `x`.
- `delete_at(i: int) -> Optional[int]`: for `0 <= i < size`, remove and return the item at `i`, shifting later items left. Otherwise return `None` and change nothing.
- `pop() -> Optional[int]`: remove and return the last item; `None` when empty.
- Shrink rule, applied after every successful `delete_at` or `pop`: if `capacity > 1` and `size <= capacity // 4`, set `capacity = capacity // 2` (copying the items).
- `get(i: int) -> Optional[int]`: value at `0 <= i < size`, else `None`.
- `size() -> int`, `capacity() -> int`.

## Edge cases
- `pop()` / `delete_at(i)` on an empty array return `None`; capacity stays as it is.
- Invalid `i` (negative or `>= size`) returns `None` and does not shrink.
- Capacity never drops below 1. At most one halving happens per removal.

## Examples
`["DynArray","append","append","append","append","append","capacity","delete_at","pop","delete_at","capacity","pop","capacity","get","get","size"]`
with args `[[],[10],[20],[30],[40],[50],[],[1],[],[5],[],[],[],[0],[1],[]]`
→ `[null,null,null,null,null,null,8,20,50,null,8,40,4,10,30,2]`.
Five appends reach capacity 8. Removing down to 2 items hits `2 <= 8 // 4`, so capacity halves to 4.

## Constraints
- At most 1000 operations.
- `-10^9 <= x <= 10^9`, `-1 <= i <= size + 1`.

## Target complexity
O(n) delete_at, O(1) amortised append/pop; O(capacity) space.
