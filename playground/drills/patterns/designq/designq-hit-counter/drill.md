# Hit counter over the last 300 seconds

**Medium** · Queue / Stack design — time-ordered queue of buckets with a running total

## Goal
Count hits that happened in the past 5 minutes.
Practise a sliding time window on a queue: expire from the front, add at the back, and keep the total so a query does not rescan.

## Contract
```python
class HitCounter:
    def __init__(self) -> None
    def hit(self, timestamp: int) -> None          # record one hit at `timestamp`
    def get_hits(self, timestamp: int) -> int      # hits with timestamp in (timestamp - 300, timestamp]
```

- Timestamps are in seconds and non-decreasing across all calls (hits and queries together).
- Several hits can share a timestamp.

## Edge cases
- `get_hits` before any hit returns `0`.
- A hit exactly 300 seconds ago has expired (`hit(10)`, `get_hits(310)` → `0`).
- Long gaps can expire everything.
- Bursts of many hits at one timestamp.

## Examples
`hit(1), hit(2), hit(3), get_hits(4) → 3, hit(300), get_hits(300) → 4, get_hits(301) → 3` (the hit at 1 expires at 301).

`get_hits(5) → 0` on a new counter.

## Constraints
- At most 1000 operations per case
- `1 <= timestamp <= 2 * 10^5`, non-decreasing

## Target complexity
Time O(1) amortised per op, space O(distinct timestamps in the window).
