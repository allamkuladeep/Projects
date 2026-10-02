from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


class MedianFinder:
    def __init__(self):
        self.lo = []        # max-heap via negation: the smaller half
        self.hi = []        # min-heap: the larger half
        # invariant: len(lo) == len(hi) or len(lo) == len(hi) + 1, and -lo[0] <= hi[0]

    def add_num(self, num: int) -> None:
        heapq.heappush(self.lo, -num)
        # TODO: move lo's largest into hi, then move hi's smallest back if hi became larger than lo
        raise NotImplementedError("TODO: rebalance the two heaps")

    def find_median(self) -> Optional[float]:
        if not self.lo:
            return None
        # TODO: odd count -> top of lo; even count -> mean of both tops
        raise NotImplementedError("TODO: read the median from the heap tops")
