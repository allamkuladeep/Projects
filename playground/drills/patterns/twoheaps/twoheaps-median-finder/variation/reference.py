from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def median_sliding_window(nums: List[int], k: int) -> List[float]:
    lo, hi = [], []             # lo: (-value, index) max-heap; hi: (value, index) min-heap
    in_lo = {}                  # index -> True if its entry was last pushed into lo
    lo_n = hi_n = 0             # live entries per heap
    start = 0                   # first index of the current window
    res = []

    def prune():
        while lo and lo[0][1] < start:
            heapq.heappop(lo)
        while hi and hi[0][1] < start:
            heapq.heappop(hi)

    for i, x in enumerate(nums):
        prune()
        if lo_n and x > -lo[0][0]:
            heapq.heappush(hi, (x, i))
            in_lo[i] = False
            hi_n += 1
        else:
            heapq.heappush(lo, (-x, i))
            in_lo[i] = True
            lo_n += 1
        if i >= k:                       # index i - k leaves the window
            if in_lo.pop(i - k):
                lo_n -= 1
            else:
                hi_n -= 1
            start = i - k + 1
        prune()
        while lo_n > hi_n + 1:
            v, j = heapq.heappop(lo)
            heapq.heappush(hi, (-v, j))
            in_lo[j] = False
            lo_n -= 1
            hi_n += 1
            prune()
        while lo_n < hi_n:
            v, j = heapq.heappop(hi)
            heapq.heappush(lo, (-v, j))
            in_lo[j] = True
            hi_n -= 1
            lo_n += 1
            prune()
        if i >= k - 1:
            if k % 2:
                res.append(float(-lo[0][0]))
            else:
                res.append((-lo[0][0] + hi[0][0]) / 2)
    return res
