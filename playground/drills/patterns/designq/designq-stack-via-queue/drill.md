# Stack using a single queue

**Easy** · Queue / Stack design — rotate the queue after each push so the newest is in front

## Goal
Implement a LIFO stack whose only storage is one FIFO queue (`collections.deque` used with `append`, `popleft`, `[0]` and `len` only).
Practise the rotation trick that turns queue order into stack order at push time.

## Contract
```python
class QueueStack:
    def __init__(self) -> None
    def push(self, x: int) -> None
    def pop(self) -> Optional[int]     # remove and return the top, None if empty
    def top(self) -> Optional[int]     # read the top, None if empty
    def empty(self) -> bool
```

- Use only queue operations on your storage; the tests check behaviour, the restriction is the exercise.

## Edge cases
- `pop`/`top` on an empty stack return `None`.
- `empty()` on a new stack is `True`.
- Pushing after pops keeps LIFO order.

## Examples
`push 1, push 2, top → 2, pop → 2, empty → False, pop → 1, empty → True`.

`pop → None` and `top → None` on a new stack.

## Constraints
- At most 1000 operations per case
- `-10^9 <= x <= 10^9`

## Target complexity
Time: push O(n), pop/top/empty O(1); space O(n).
