# Array-backed max-heap

**Easy** · Binary heap — the same sift up / sift down with every comparison flipped

## Goal
Implement a max-heap from scratch on a plain Python list (no `heapq`, and no negating values into a min-heap).
The twist: the root is the largest value, so a parent must never be smaller than either child.

## Contract
```python
class MaxHeap:
    def __init__(self) -> None
    def push(self, val: int) -> None
    def pop(self) -> Optional[int]     # remove and return the largest value
    def peek(self) -> Optional[int]    # largest value without removing it
    def size(self) -> int
```

- `pop()` and `peek()` on an empty heap return `None`.
- Duplicates are allowed; each pushed copy is popped once.

## Edge cases
- `pop` / `peek` on an empty heap.
- Many equal values.
- Negative values only.

## Examples
`ops = ["MaxHeap","push","push","push","peek","pop","pop","size"]`, `args = [[],[5],[1],[3],[],[],[],[]]` → `[null,null,null,null,5,5,3,1]`.

`ops = ["MaxHeap","pop","push","push","pop","pop","peek"]`, `args = [[],[],[-4],[-4],[],[],[]]` → `[null,null,null,null,-4,-4,null]`.

## Constraints
- `1 <= len(ops) <= 800`
- `-10^6 <= val <= 10^6`

## Target complexity
Time O(log n) per push/pop, O(1) peek/size; space O(n).
