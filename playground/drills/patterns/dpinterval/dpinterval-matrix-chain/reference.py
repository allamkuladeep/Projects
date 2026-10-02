from typing import List, Optional
from core.structures import ListNode, TreeNode


def matrix_chain(dims: List[int]) -> int:
    n = len(dims) - 1
    cost = [[0] * n for _ in range(n)]
    for length in range(2, n + 1):
        for i in range(0, n - length + 1):
            j = i + length - 1
            di, dj = dims[i], dims[j + 1]
            ci = cost[i]
            ci[j] = min(ci[k] + cost[k + 1][j] + di * dims[k + 1] * dj for k in range(i, j))
    return cost[0][n - 1]
