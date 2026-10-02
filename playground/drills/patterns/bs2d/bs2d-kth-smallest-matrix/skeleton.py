from typing import List, Optional
from core.structures import ListNode, TreeNode


def count_le(matrix: List[List[int]], x: int) -> int:
    """Cells <= x, walking from the bottom-left corner."""
    n = len(matrix)
    r, c, count = n - 1, 0, 0
    while r >= 0 and c < n:
        if matrix[r][c] <= x:
            # TODO: the whole column c from row 0 to r is <= x -- add it and move right
            raise NotImplementedError("TODO: count the column and move right")
        else:
            r -= 1
    return count


def kth_smallest(matrix: List[List[int]], k: int) -> int:
    lo, hi = matrix[0][0], matrix[-1][-1]
    while lo < hi:
        mid = (lo + hi) // 2
        if count_le(matrix, mid) >= k:
            hi = mid
        else:
            lo = mid + 1
    return lo
