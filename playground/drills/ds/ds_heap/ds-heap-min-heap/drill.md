# Array-backed min-heap (push, pop, peek)

**Easy** · Binary heap — complete tree in a list: sift up on push, sift down on pop

## Goal
Implement a min-heap from scratch on a plain Python list (no `heapq`).
Practise the two core heap moves: **sift up** after appending a value, and **sift down** after moving the last value to the root.

## Contract
```python
class MinHeap:
    def __init__(self) -> None
    def push(self, val: int) -> None
    def pop(self) -> Optional[int]     # remove and return the smallest value
    def peek(self) -> Optional[int]    # smallest value without removing it
    def size(self) -> int
```

- `pop()` and `peek()` on an empty heap return `None`.
- Duplicates are allowed; each pushed copy is popped once.
- Ops are given LeetCode style: `ops[0]` is the constructor, and the expected list has `null` for the constructor and for every `push`.

## Edge cases
- `pop` / `peek` on an empty heap (also right after the heap was emptied).
- Many equal values.
- Negative values.
- Long runs of pushes followed by long runs of pops.

## Examples
`ops = ["MinHeap","push","push","push","peek","pop","pop","size"]`, `args = [[],[5],[1],[3],[],[],[],[]]` → `[null,null,null,null,1,1,3,1]`.
After pushing 5, 1, 3 the root is 1. Popping returns 1, then 3, leaving one value.

`ops = ["MinHeap","pop","peek","size","push","push","pop","pop","pop"]` → `[null,null,null,0,null,null,2,2,null]` (empty-heap sentinels and duplicates).

## Constraints
- `1 <= len(ops) <= 800`
- `-10^6 <= val <= 10^6`

## Target complexity
Time O(log n) per push/pop, O(1) peek/size; space O(n).
