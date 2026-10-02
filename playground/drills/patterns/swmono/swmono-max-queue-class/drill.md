# FIFO queue with O(1) amortized max
**Medium** · Monotonic Deque (window max/min) — the monotonic queue as a reusable class
## Goal
Implement a first-in-first-out queue that also reports its maximum. Practise the monotonic queue
on its own: a second deque keeps only values that can still become the maximum.
## Contract
`MaxQueue()` creates an empty queue.
- `push(x: int) -> None` appends `x` at the back.
- `pop() -> Optional[int]` removes and returns the front value, or returns `None` if the queue is empty.
- `get_max() -> Optional[int]` returns the largest value currently in the queue, or `None` if empty.
## Edge cases
- `pop()` and `get_max()` on an empty queue return `None`.
- Duplicate maxima: popping one copy keeps the other as the max.
## Examples
`ops = ["MaxQueue", "push", "push", "get_max", "pop", "get_max", "pop", "pop", "get_max"]`,
`args = [[], [1], [3], [], [], [], [], [], []]` → `[null, null, null, 3, 1, 3, 3, null, null]`.
After pushing 1 and 3 the max is 3; popping removes 1 (FIFO), so the max stays 3.
## Constraints
- At most 1000 ops per case (including the constructor)
- `-10^4 <= x <= 10^4`
## Target complexity
Time O(1) amortized per op, space O(n).
