from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_cost(n: int, cuts: List[int]) -> int:
    p = [0] + sorted(cuts) + [n]
    m = len(p)
    cost = [[0] * m for _ in range(m)]     # cost[i][j]: piece between p[i] and p[j]
    for gap in range(2, m):
        for i in range(0, m - gap):
            j = i + gap
            best = None
            for k in range(i + 1, j):
                # TODO: candidate = cost[i][k] + cost[k][j]; keep the smallest in best
                raise NotImplementedError("TODO: try p[k] as the first cut of this piece")
            cost[i][j] = best + p[j] - p[i]
    return cost[0][m - 1]
