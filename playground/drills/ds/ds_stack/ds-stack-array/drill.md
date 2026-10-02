# Fixed-capacity array stack

**Easy** · Stack — LIFO on a preallocated array with a top index

## Goal
Implement a bounded stack on a fixed-size backing list. Practise the array stack: a single `top` counter is both the size and the next free slot, so every operation is O(1) with no shifting.

## Contract
`class ArrayStack`
- `ArrayStack(capacity: int)`: empty stack that holds at most `capacity` items (`capacity >= 1`).
- `push(x: int) -> bool`: push and return `True`; when full, change nothing and return `False`.
- `pop() -> Optional[int]`: remove and return the top item; `None` when empty.
- `peek() -> Optional[int]`: top item without removing it; `None` when empty.
- `is_empty() -> bool`, `is_full() -> bool`, `size() -> int`.

## Edge cases
- `pop()` / `peek()` on an empty stack return `None`.
- `push` on a full stack returns `False`; a later `pop` frees a slot again.
- `capacity == 1` is allowed.

## Examples
`["ArrayStack","push","push","push","is_full","peek","pop","pop","pop","is_empty","size"]`
with args `[[2],[1],[2],[3],[],[],[],[],[],[],[]]`
→ `[null,true,true,false,true,2,2,1,null,true,0]`.

## Constraints
- At most 1000 operations, `1 <= capacity <= 50`.
- `-10^9 <= x <= 10^9`.

## Target complexity
O(1) per operation; O(capacity) space.
