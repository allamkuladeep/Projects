from typing import List, Optional
from core.structures import ListNode, TreeNode


class FenwickTree:
    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (n + 1)

    def add(self, i: int, delta: int) -> None:
        j = i + 1
        while j <= self.n:
            self.tree[j] += delta
            j += j & -j

    def prefix_sum(self, i: int) -> int:
        j = i + 1
        total = 0
        while j > 0:
            total += self.tree[j]
            j -= j & -j
        return total
