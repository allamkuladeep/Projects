# Circular queue (fixed-size ring buffer)

**Medium** · Queue / deque — ring buffer with head index and count

## Goal
Implement a bounded FIFO queue on a fixed list of size `k` where both ends move around the array modulo `k`. Practise the ring buffer: a `head` index plus a `count` describe the queue exactly, and nothing is ever shifted.

## Contract
`class CircularQueue`
- `CircularQueue(k: int)`: empty queue with room for `k >= 1` items.
- `en_queue(x: int) -> bool`: add at the back; `False` (no change) when full.
- `de_queue() -> bool`: remove the front item; `False` when empty.
- `front() -> int`: front item, or `-1` when empty.
- `rear() -> int`: back item, or `-1` when empty.
- `is_empty() -> bool`, `is_full() -> bool`.

## Edge cases
- `front()` / `rear()` on an empty queue return `-1`; `de_queue()` returns `False`.
- `en_queue` on a full queue returns `False`.
- `k == 1`: the single slot is both front and rear.
- Indices wrap around after repeated enqueue/dequeue cycles.

## Examples
`["CircularQueue","en_queue","en_queue","en_queue","en_queue","rear","is_full","de_queue","en_queue","rear"]`
with args `[[3],[1],[2],[3],[4],[],[],[],[4],[]]`
→ `[null,true,true,true,false,3,true,true,true,4]`.

## Constraints
- At most 1000 operations, `1 <= k <= 100`.
- `0 <= x <= 1000`.

## Target complexity
O(1) per operation; O(k) space.
