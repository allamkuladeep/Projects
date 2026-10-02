# Front-middle-back queue

**Medium** · Queue / Stack design — two balanced deques meeting at the middle

## Goal
Design a queue that supports push and pop at the front, the middle and the back.
Practise keeping two deques balanced so the middle is always at their seam and every operation is O(1).

## Contract
```python
class FrontMiddleBackQueue:
    def __init__(self) -> None
    def push_front(self, x: int) -> None
    def push_middle(self, x: int) -> None   # x ends up at index len // 2 (len before the push)
    def push_back(self, x: int) -> None
    def pop_front(self) -> int              # -1 if empty
    def pop_middle(self) -> int             # removes index (len - 1) // 2; -1 if empty
    def pop_back(self) -> int               # -1 if empty
```

- With two middle candidates the frontmost one is used: pushing 6 into `[1, 2, 3, 4, 5]` gives `[1, 2, 6, 3, 4, 5]`; popping the middle of `[1, 2, 3, 4, 5, 6]` returns `3`.

## Edge cases
- Every pop on an empty queue returns `-1`.
- `push_middle` on an empty queue makes a one-element queue.
- `pop_middle` on a single element removes it.

## Examples
`push_front 1 → [1]`, `push_back 2 → [1, 2]`, `push_middle 3 → [1, 3, 2]`, `push_middle 4 → [1, 4, 3, 2]`,
`pop_front → 1`, `pop_middle → 3`, `pop_middle → 4`, `pop_back → 2`, `pop_front → -1`.

## Constraints
- At most 1000 operations per case
- `1 <= x <= 10^9`

## Target complexity
Time O(1) per op, space O(n).
