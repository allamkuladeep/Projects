# 56. Merge Intervals

**Medium** · Arrays & Hashing → *Intervals / Sweep Line*

Given a list of closed intervals `[start, end]`, merge every pair that overlaps and return the merged list sorted by start.

**Example**
```
[[1,3],[2,6],[8,10],[15,18]] -> [[1,6],[8,10],[15,18]]
[[1,4],[4,5]] -> [[1,5]]        (touching counts as overlapping)
```
**Constraints:** 1 <= len(intervals) <= 10^4.

*Amazon SDE2 OA (Feb 2026) asked a variation of this problem.*
