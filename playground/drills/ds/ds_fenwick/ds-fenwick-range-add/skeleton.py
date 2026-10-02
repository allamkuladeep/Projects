from typing import List, Optional
from core.structures import ListNode, TreeNode


class RangeAddBIT:
    def __init__(self, nums: List[int]):
        self.n = len(nums)
        self.base = list(nums)
        self.tree = [0] * (self.n + 1)     # BIT over the difference array of the added deltas

    def _add(self, i: int, delta: int) -> None:
        j = i + 1
        while j <= self.n:
            self.tree[j] += delta
            j += j & -j

    def _prefix(self, i: int) -> int:
        j = i + 1
        total = 0
        while j > 0:
            total += self.tree[j]
            j -= j & -j
        return total

    def range_add(self, l: int, r: int, delta: int) -> None:
        # TODO: +delta at l, and -delta at r + 1 when r + 1 < n
        raise NotImplementedError("TODO: two point updates on the difference array")

    def point_query(self, i: int) -> int:
        # TODO: the original value plus the prefix sum of deltas up to i
        raise NotImplementedError("TODO: prefix sum of the difference array")
