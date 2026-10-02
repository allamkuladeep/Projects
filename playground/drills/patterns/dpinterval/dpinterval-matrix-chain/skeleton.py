from typing import List, Optional
from core.structures import ListNode, TreeNode


def matrix_chain(dims: List[int]) -> int:
    n = len(dims) - 1                       # number of matrices
    cost = [[0] * n for _ in range(n)]
    for length in range(2, n + 1):
        for i in range(0, n - length + 1):
            j = i + length - 1
            best = None
            for k in range(i, j):
                # TODO: (i..k)(k+1..j) costs cost[i][k] + cost[k+1][j] + dims[i]*dims[k+1]*dims[j+1]
                raise NotImplementedError("TODO: try splitting after matrix k")
            cost[i][j] = best
    return cost[0][n - 1]
