from typing import List, Optional
from core.structures import ListNode, TreeNode


class FenwickTree:
    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (n + 1)          # 1-based; tree[j] covers (j - lowbit(j), j]

    def add(self, i: int, delta: int) -> None:
        j = i + 1
        while j <= self.n:
            self.tree[j] += delta
            # TODO: climb to the next node responsible for j: add the lowest set bit
            raise NotImplementedError("TODO: j += j & -j")

    def prefix_sum(self, i: int) -> int:
        j = i + 1
        total = 0
        while j > 0:
            total += self.tree[j]
            # TODO: drop to the previous disjoint block: strip the lowest set bit
            raise NotImplementedError("TODO: j -= j & -j")
        return total
