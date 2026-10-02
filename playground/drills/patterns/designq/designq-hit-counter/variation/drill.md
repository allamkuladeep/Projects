# Logger rate limiter

**Easy** · Queue / Stack design — last-printed map trimmed by a time-ordered queue

## Goal
Design a logger that prints a message only if the same message has not been printed in the last 10 seconds.
The twist: the map of last-print times grows without bound unless a queue of recent prints is used to forget messages older than the window.

## Contract
```python
class Logger:
    def __init__(self) -> None
    def should_print(self, timestamp: int, message: str) -> bool
```

- Returns `True` (and records a print) if `message` was never printed or was last printed at a time `<= timestamp - 10`; otherwise `False` (nothing is recorded).
- Timestamps are non-decreasing.

## Edge cases
- The same message twice at the same timestamp: the second call returns `False`.
- Exactly 10 seconds later the message may print again.
- A refused call does not reset the 10-second timer.

## Examples
`should_print(1, "foo") → True`, `(2, "bar") → True`, `(3, "foo") → False`, `(8, "bar") → False`, `(10, "foo") → False`, `(11, "foo") → True`.

`should_print(0, "a") → True`, then `(0, "a") → False`.

## Constraints
- At most 1000 operations per case
- `0 <= timestamp <= 10^5`, non-decreasing; messages are short lowercase strings

## Target complexity
Time O(1) amortised per op, space O(messages printed in the last 10 s).
