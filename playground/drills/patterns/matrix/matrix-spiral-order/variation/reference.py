from typing import List, Optional
from core.structures import ListNode, TreeNode
def diagonal_order(matrix: List[List[int]]) -> List[int]:
    if not matrix:
        return []
    m, n = len(matrix), len(matrix[0])
    res = []
    for d in range(m + n - 1):
        hi_r, lo_r = min(d, m - 1), max(0, d - n + 1)
        diag = [matrix[r][d - r] for r in range(hi_r, lo_r - 1, -1)]
        if d % 2 == 1:
            diag.reverse()
        res.extend(diag)
    return res
