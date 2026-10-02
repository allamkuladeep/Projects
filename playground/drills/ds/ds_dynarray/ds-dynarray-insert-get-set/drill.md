# Dynamic array: insert at index, get and set

**Easy** · Dynamic array — shift right on insert, bounds-checked random access

## Goal
Extend the doubling array with positional insert and in-place update. Practise shifting a suffix one slot right inside the backing list and validating indices before touching storage.

## Contract
`class DynArray`
- `DynArray()`: capacity 1, size 0.
- `append(x: int) -> None`: double the capacity when full, then store `x` at the end.
- `insert(i: int, x: int) -> bool`: valid for `0 <= i <= size`. Double when full, shift items `i..size-1` one slot right, store `x` at `i`, return `True`. An invalid `i` changes nothing and returns `False`.
- `get(i: int) -> Optional[int]`: value at `0 <= i < size`, else `None`.
- `set(i: int, x: int) -> bool`: overwrite index `0 <= i < size` and return `True`; otherwise `False`.
- `size() -> int`, `capacity() -> int`.

## Edge cases
- `insert(size, x)` behaves like append; `insert(0, x)` on an empty array is valid.
- Negative indices are invalid everywhere (`get(-1)` is `None`, `set(-1, x)` and `insert(-1, x)` are `False`).
- A failed insert does not grow the capacity.

## Examples
`["DynArray","append","append","insert","insert","get","set","get","insert","set","size","capacity"]`
with args `[[],[1],[3],[1,2],[0,0],[2],[3,9],[3],[9,5],[4,1],[],[]]` → `[null,null,null,true,true,2,true,9,false,false,4,4]`.
After the inserts the array is `[0,1,2,3]`; `set(3,9)` makes it `[0,1,2,9]`.

## Constraints
- At most 1000 operations.
- `-10^9 <= x <= 10^9`, `-1 <= i <= size + 1`.

## Target complexity
O(n) insert, O(1) get/set, O(1) amortised append; O(capacity) space.
