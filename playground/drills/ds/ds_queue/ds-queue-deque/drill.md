# Circular double-ended queue

**Medium** · Queue / deque — ring buffer that grows and shrinks at both ends

## Goal
Implement a bounded deque on a fixed list of size `k` with O(1) insert and delete at both ends. Practise moving the `head` index backwards with modular arithmetic (`(head - 1) % k`) as well as forwards.

## Contract
`class CircularDeque`
- `CircularDeque(k: int)`: empty deque with room for `k >= 1` items.
- `insert_front(x: int) -> bool`, `insert_last(x: int) -> bool`: `False` (no change) when full.
- `delete_front() -> bool`, `delete_last() -> bool`: `False` when empty.
- `get_front() -> int`, `get_rear() -> int`: the item at that end, or `-1` when empty.
- `is_empty() -> bool`, `is_full() -> bool`.

## Edge cases
- `get_front()` / `get_rear()` on an empty deque return `-1`; deletes return `False`.
- Inserts on a full deque return `False`.
- With one item, front and rear are the same item.
- Mixed front/back operations wrap the head index around in both directions.

## Examples
`["CircularDeque","insert_last","insert_last","insert_front","insert_front","get_rear","is_full","delete_last","insert_front","get_front"]`
with args `[[3],[1],[2],[3],[4],[],[],[],[4],[]]`
→ `[null,true,true,true,false,2,true,true,true,4]`.

## Constraints
- At most 1000 operations, `1 <= k <= 100`.
- `0 <= x <= 1000`.

## Target complexity
O(1) per operation; O(k) space.
