from typing import List, Optional
from core.structures import ListNode, TreeNode


def maximal_square(matrix: List[List[int]]) -> int:
    cols = len(matrix[0])
    prev = [0] * (cols + 1)
    best = 0
    for row in matrix:
        cur = [0] * (cols + 1)
        for c in range(1, cols + 1):
            if row[c - 1] == 1:
                s = 1 + min(prev[c], cur[c - 1], prev[c - 1])
                cur[c] = s
                if s > best:
                    best = s
        prev = cur
    return best * best
