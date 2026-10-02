# 362. Design Hit Counter

**Medium** · Stack & Queue → *Queue / Stack design*

Design a hit counter that counts hits in the **past 5 minutes (300 seconds)**: `hit(timestamp)` and `getHits(timestamp)` (timestamps in seconds, non-decreasing).

**Example**
```
hit(1); hit(2); hit(3); getHits(4) -> 3; hit(300); getHits(300) -> 4; getHits(301) -> 3
```
*Apple 6-month frequency 87.5%.* Follow-up: what if hits per second are huge? (bucket by second: two arrays of 300).
