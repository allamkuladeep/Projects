# Overwriting ring buffer

**Medium** · Queue / deque — ring buffer that drops the oldest item when full

## Goal
A fixed-size buffer that never rejects a write: when full, the newest write overwrites the oldest item (like a log or audio buffer). The twist on the circular queue: a full write moves `head` forward instead of failing.

## Contract
`class RingBuffer`
- `RingBuffer(k: int)`: empty buffer with `k >= 1` slots.
- `write(x: int) -> Optional[int]`: append `x`. If the buffer was full, the oldest item is overwritten and returned; otherwise return `None`.
- `read() -> Optional[int]`: remove and return the oldest item; `None` when empty.
- `size() -> int`.
- `snapshot() -> List[int]`: items from oldest to newest, without removing them.

## Edge cases
- `read()` on an empty buffer returns `None`; `snapshot()` returns `[]`.
- With `k == 1` every write after the first returns the previous value.

## Examples
`["RingBuffer","write","write","write","snapshot","read","read","read","size"]`
with args `[[2],[1],[2],[3],[],[],[],[],[]]`
→ `[null,null,null,1,[2,3],2,3,null,0]`.
The third write finds the buffer full and overwrites `1`.

## Constraints
- At most 1000 operations, `1 <= k <= 100`.
- `-10^9 <= x <= 10^9`.

## Target complexity
O(1) per write/read/size, O(k) per snapshot; O(k) space.
