from typing import List, Optional
from core.structures import ListNode, TreeNode


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rnk = [0] * n

    def find(self, x: int) -> int:
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rnk[ra] < self.rnk[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rnk[ra] == self.rnk[rb]:
            self.rnk[ra] += 1
        return True

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)

    def rank(self, x: int) -> int:
        return self.rnk[x]
