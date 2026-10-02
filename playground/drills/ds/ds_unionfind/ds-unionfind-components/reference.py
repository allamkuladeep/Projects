from typing import List, Optional
from core.structures import ListNode, TreeNode


class ComponentTracker:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n
        self.best = 1

    def _find(self, x: int) -> int:
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a: int, b: int) -> bool:
        ra, rb = self._find(a), self._find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.components -= 1
        self.best = max(self.best, self.size[ra])
        return True

    def count(self) -> int:
        return self.components

    def size_of(self, x: int) -> int:
        return self.size[self._find(x)]

    def largest(self) -> int:
        return self.best
