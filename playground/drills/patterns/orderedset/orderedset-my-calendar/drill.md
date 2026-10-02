# Calendar booking without double bookings

**Medium** · Ordered set via bisect (sorted list) — bisect for the neighbouring bookings

## Goal
Book half-open intervals `[start, end)` and refuse any booking that overlaps an accepted one.
Practise using an ordered set as an interval index: after one bisect, only the predecessor and the successor need checking.

## Contract
```python
class MyCalendar:
    def __init__(self) -> None
    def book(self, start: int, end: int) -> bool   # True and store it if it overlaps nothing, else False
```

- Intervals are half-open: `[10, 20)` and `[20, 30)` do not overlap.
- `start < end`.

## Edge cases
- Touching intervals are both accepted.
- A booking that contains an existing one, or is contained by one, is refused.
- A refused booking is not stored.

## Examples
`book(10, 20) → True`, `book(15, 25) → False`, `book(20, 30) → True`, `book(5, 10) → True`.

`book(0, 100) → True`, `book(50, 51) → False`, `book(100, 101) → True`.

## Constraints
- At most 1000 operations per case
- `0 <= start < end <= 10^9`

## Target complexity
Time O(log n) search plus O(n) insert shift per booking, space O(n).
