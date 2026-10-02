from typing import List, Optional
from core.structures import ListNode, TreeNode


def count_le(matrix: List[List[int]], x: int) -> int:
    """Cells <= x, walking from the bottom-left corner."""
    n = len(matrix)
    r, c, count = n - 1, 0, 0
    while r >= 0 and c < n:
        if matrix[r][c] <= x:
            count += r + 1
            c += 1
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
