from typing import List, Optional
from core.structures import ListNode, TreeNode


class NumArray:
    def __init__(self, nums: List[int]):
        self.n = len(nums)
        self.nums = list(nums)
        self.tree = [0] * (self.n + 1)
        for j in range(1, self.n + 1):          # O(n) build
            self.tree[j] += nums[j - 1]
            p = j + (j & -j)
            if p <= self.n:
                self.tree[p] += self.tree[j]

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

    def update(self, i: int, val: int) -> None:
        self._add(i, val - self.nums[i])
        self.nums[i] = val

    def sum_range(self, l: int, r: int) -> int:
        return self._prefix(r) - self._prefix(l - 1)
