# 239. Sliding Window Maximum

**Hard** · Two Pointers & Sliding Window → *Monotonic Deque (window max/min)*

Return the maximum of every contiguous window of size `k` as it slides left to right.

**Example**
```
nums=[1,3,-1,-3,5,3,6,7], k=3 -> [3,3,5,5,6,7]
```
**Constraints:** 1 <= k <= len(nums) <= 10^5.

*Microsoft (2026): "sliding window problems with max heap" - know both the heap (with lazy deletion) and the O(n) deque approach.*
