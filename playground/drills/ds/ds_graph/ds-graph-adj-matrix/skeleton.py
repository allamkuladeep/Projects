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
        # TODO: set the cell and bump out-degree of u and in-degree of v
        raise NotImplementedError("TODO: add the edge")

    def remove_edge(self, u: int, v: int) -> bool:
        if not self.mat[u][v]:
            return False
        # TODO: clear the cell and decrement both degree counters
        raise NotImplementedError("TODO: remove the edge")

    def has_edge(self, u: int, v: int) -> bool:
        return self.mat[u][v] == 1

    def out_degree(self, u: int) -> int:
        return self.outd[u]

    def in_degree(self, v: int) -> int:
        return self.ind[v]

    def neighbors(self, u: int) -> List[int]:
        # TODO: scan row u and collect every column holding a 1
        raise NotImplementedError("TODO: scan the row")
