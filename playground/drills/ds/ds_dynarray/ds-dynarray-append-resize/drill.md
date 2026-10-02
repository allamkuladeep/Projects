# Dynamic array: append with doubling

**Easy** · Dynamic array — amortised doubling on append

## Goal
Build a growable array on top of a fixed-size backing list. Practise the amortised-doubling technique: keep `size` and `capacity` separately, and when an append finds the array full, allocate a list twice as large and copy the existing items over.

## Contract
`class DynArray`
- `DynArray()` starts with `capacity() == 1` and `size() == 0`.
- `append(x: int) -> None`: if `size == capacity`, grow the capacity to `2 * capacity` first, then store `x` at index `size`.
- `get(i: int) -> Optional[int]`: the value at index `i` for `0 <= i < size`; any other `i` (including negative) returns `None`.
- `size() -> int`: number of stored items.
- `capacity() -> int`: length of the backing storage.

## Edge cases
- `get` on an empty array, or with `i == size`, or with `i == -1` returns `None` (no Python negative indexing).
- `capacity()` before any append is `1`.
- Capacity only ever grows here: 1, 2, 4, 8, ...

## Examples
`["DynArray","append","capacity","append","capacity","append","capacity","size","get","get"]`
with args `[[],[5],[],[7],[],[9],[],[],[2],[3]]` → `[null,null,1,null,2,null,4,3,9,null]`.
The first append fits in capacity 1; the second doubles to 2; the third doubles to 4. `get(3)` is out of range.

## Constraints
- At most 1000 operations (including the constructor).
- `-10^9 <= x <= 10^9`, `-1 <= i <= size + 1`.

## Target complexity
O(1) amortised append, O(1) get; O(capacity) space.
