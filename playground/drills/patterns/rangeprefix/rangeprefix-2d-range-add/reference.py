from typing import List, Optional
from core.structures import ListNode, TreeNode
def apply_rect_adds(m: int, n: int, updates: List[List[int]]) -> List[List[int]]:
    D = [[0] * (n + 1) for _ in range(m + 1)]
    for r1, c1, r2, c2, v in updates:
        D[r1][c1] += v
        D[r1][c2 + 1] -= v
        D[r2 + 1][c1] -= v
        D[r2 + 1][c2 + 1] += v
    out = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            up = out[i - 1][j] if i else 0
            left = out[i][j - 1] if j else 0
            diag = out[i - 1][j - 1] if i and j else 0
            out[i][j] = D[i][j] + up + left - diag
    return out
