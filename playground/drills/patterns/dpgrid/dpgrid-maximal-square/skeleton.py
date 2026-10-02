from typing import List, Optional
from core.structures import ListNode, TreeNode


def maximal_square(matrix: List[List[int]]) -> int:
    cols = len(matrix[0])
    prev = [0] * (cols + 1)          # side lengths of the previous row, shifted by one
    best = 0
    for row in matrix:
        cur = [0] * (cols + 1)
        for c in range(1, cols + 1):
            if row[c - 1] == 1:
                # TODO: cur[c] = 1 + min(prev[c], cur[c-1], prev[c-1]); track the best side
                raise NotImplementedError("TODO: square side ending at this cell")
        prev = cur
    return best * best
