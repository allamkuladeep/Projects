# Stack with increment of the bottom k items

**Medium** · Stack — array stack with lazy per-slot increments

## Goal
A bounded array stack that can also add `val` to its bottom `k` items. The twist: doing that eagerly is O(k); a lazy increment array keeps every operation O(1).

## Contract
`class CustomStack`
- `CustomStack(max_size: int)`: empty stack holding at most `max_size` items.
- `push(x: int) -> None`: push `x` unless the stack is full (then ignore it).
- `pop() -> int`: remove and return the top item (including all increments applied to it); `-1` when empty.
- `increment(k: int, val: int) -> None`: add `val` to each of the bottom `min(k, size)` items.

## Edge cases
- `pop()` on an empty stack returns `-1`.
- `increment` with `k > size` affects every item; on an empty stack it does nothing.
- Pushes beyond `max_size` are ignored silently.

## Examples
`["CustomStack","push","push","pop","push","push","push","increment","increment","pop","pop","pop","pop"]`
with args `[[3],[1],[2],[],[2],[3],[4],[5,100],[2,100],[],[],[],[]]`
→ `[null,null,null,2,null,null,null,null,null,103,202,201,-1]`.

## Constraints
- At most 1000 operations, `1 <= max_size <= 1000`.
- `1 <= x <= 1000`, `1 <= k <= 1005`, `0 <= val <= 100`.

## Target complexity
O(1) per operation; O(max_size) space.
