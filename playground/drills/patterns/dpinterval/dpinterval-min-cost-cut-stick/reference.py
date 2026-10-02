from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_cost(n: int, cuts: List[int]) -> int:
    p = [0] + sorted(cuts) + [n]
    m = len(p)
    cost = [[0] * m for _ in range(m)]
    for gap in range(2, m):
        for i in range(0, m - gap):
            j = i + gap
            ci = cost[i]
            best = min(ci[k] + cost[k][j] for k in range(i + 1, j))
            ci[j] = best + p[j] - p[i]
    return cost[0][m - 1]
