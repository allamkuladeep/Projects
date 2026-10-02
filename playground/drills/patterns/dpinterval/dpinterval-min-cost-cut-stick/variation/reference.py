from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_score_triangulation(values: List[int]) -> int:
    v = values
    n = len(v)
    best = [[0] * n for _ in range(n)]
    for gap in range(2, n):
        for i in range(0, n - gap):
            j = i + gap
            bi = best[i]
            vij = v[i] * v[j]
            bi[j] = min(bi[k] + best[k][j] + vij * v[k] for k in range(i + 1, j))
    return best[0][n - 1]
