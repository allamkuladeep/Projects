from typing import List, Optional
from core.structures import ListNode, TreeNode


class MatrixGraph:
    def __init__(self, n: int):
        self.n = n
        self.mat = [[0] * n for _ in range(n)]
        self.outd = [0] * n
        self.ind = [0] * n

    def add_edge(self, u: int, v: int) -> bool:
        if self.mat[u][v]:
            return False
        self.mat[u][v] = 1
        self.outd[u] += 1
        self.ind[v] += 1
        return True

    def remove_edge(self, u: int, v: int) -> bool:
        if not self.mat[u][v]:
            return False
        self.mat[u][v] = 0
        self.outd[u] -= 1
        self.ind[v] -= 1
        return True

    def has_edge(self, u: int, v: int) -> bool:
        return self.mat[u][v] == 1

    def out_degree(self, u: int) -> int:
        return self.outd[u]

    def in_degree(self, v: int) -> int:
        return self.ind[v]

    def neighbors(self, u: int) -> List[int]:
        row = self.mat[u]
        return [v for v in range(self.n) if row[v]]
