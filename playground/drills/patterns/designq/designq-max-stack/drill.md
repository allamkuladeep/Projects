# Max stack with pop_max

**Hard** · Queue / Stack design — stack + max-heap with lazy deletion by id

## Goal
Design a stack that also supports reading and removing its maximum element.
Practise pairing two structures over the same items: a list for LIFO order and a heap for max order, kept consistent by marking removed ids dead instead of searching.

## Contract
```python
class MaxStack:
    def __init__(self) -> None
    def push(self, x: int) -> None
    def pop(self) -> Optional[int]        # remove and return the top
    def top(self) -> Optional[int]        # read the top
    def peek_max(self) -> Optional[int]   # read the maximum
    def pop_max(self) -> Optional[int]    # remove and return the maximum; if several, the one closest to the top
```

- Every read or remove on an empty stack returns `None`.
- Per-op output is a list with `null` for the constructor and for `push`.

## Edge cases
- `pop`, `top`, `peek_max`, `pop_max` on an empty stack return `None`.
- Duplicate maxima: `pop_max` removes the most recently pushed copy.
- `pop_max` may remove an element from the middle; later `pop`s must skip it.

## Examples
`push 5, push 1, push 5, top → 5, pop_max → 5 (the upper 5), top → 1, peek_max → 5, pop → 1, top → 5`.

On an empty stack `pop` and `peek_max` return `None`.

## Constraints
- At most 1000 operations per case (including the constructor)
- `-10^5 <= x <= 10^5`

## Target complexity
Time O(log n) amortised per op, space O(n).
