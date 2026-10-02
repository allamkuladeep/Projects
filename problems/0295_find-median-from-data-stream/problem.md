# 295. Find Median from Data Stream

**Hard** · Heap / Priority Queue → *Two Heaps / running median*

Design `MedianFinder` with `addNum(num)` and `findMedian()` over a growing stream of integers.

**Example**
```
addNum(1); addNum(2); findMedian() -> 1.5; addNum(3); findMedian() -> 2.0
```
*Google (2026, round 2) asked a twist: an infinite stream, return any value between the nearest powers of two of the median in O(1) space (bucket by power-of-two ranges).*
