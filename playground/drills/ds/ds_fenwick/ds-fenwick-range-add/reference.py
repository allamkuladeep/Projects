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
        self._add(l, delta)
        if r + 1 < self.n:
            self._add(r + 1, -delta)

    def point_query(self, i: int) -> int:
        return self.base[i] + self._prefix(i)
