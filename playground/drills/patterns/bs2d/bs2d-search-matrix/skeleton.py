from typing import List, Optional
from core.structures import ListNode, TreeNode


def search_matrix(matrix: List[List[int]], target: int) -> bool:
    m, n = len(matrix), len(matrix[0])
    lo, hi = 0, m * n - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        # TODO: read the cell for flat index mid, compare with target, move lo or hi
        raise NotImplementedError("TODO: map mid to (row, col) and compare")
    return False
