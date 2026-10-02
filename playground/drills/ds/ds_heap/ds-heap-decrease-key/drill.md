# Indexed min-heap with decrease-key

**Hard** · Binary heap — a position map lets you find a key's slot and sift it up in O(log n)

## Goal
Build the priority queue that Dijkstra and Prim want: a min-heap of keys with priorities, plus a `key -> index` map so a key's priority can be lowered in place.
Practise keeping the position map in sync on every swap, and sifting up after `decrease_key`.

## Contract
```python
class IndexedMinHeap:
    def __init__(self) -> None
    def push(self, key: int, priority: int) -> None        # key is not currently in the heap
    def pop(self) -> Optional[List[int]]                    # remove and return [key, priority] with the smallest priority
    def peek(self) -> Optional[List[int]]                   # [key, priority] of the minimum, not removed
    def decrease_key(self, key: int, priority: int) -> None # key is in the heap and priority <= its current priority
    def contains(self, key: int) -> bool
```

- Entries are ordered by `(priority, key)`: equal priorities pop the smaller key first.
- `pop()` and `peek()` on an empty heap return `None`.
- A popped key may be pushed again later with a new priority.
- The generator only calls `push` for keys not in the heap, and `decrease_key` for keys in the heap with a priority that is not larger.

## Edge cases
- `pop` / `peek` on an empty heap.
- `decrease_key` with the same priority (no change in order).
- `decrease_key` on the current root, or on a deep leaf that becomes the new root.
- Ties on priority, broken by key.
- Negative priorities.

## Examples
`push(1, 50)`, `push(2, 30)`, `push(3, 40)` → `peek()` is `[2, 30]`.
`decrease_key(3, 10)` → `peek()` is `[3, 10]`; `pop()` returns `[3, 10]`, then `pop()` returns `[2, 30]`.
`contains(3)` is `false`, `contains(1)` is `true`.
The expected list for that sample is `[null,null,null,null,[2,30],null,[3,10],[3,10],[2,30],false,true]`.

Ties: `push(7, 5)`, `push(4, 5)`, then `pop()` → `[4, 5]`, `pop()` → `[7, 5]`, `pop()` → `null`.

## Constraints
- `1 <= len(ops) <= 600`
- `0 <= key <= 3 * len(ops) + 5`
- `-10^6 <= priority <= 10^6`

## Target complexity
Time O(log n) per push/pop/decrease_key, O(1) peek/contains; space O(n).
