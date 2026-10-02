from typing import List, Optional
from core.structures import ListNode, TreeNode
def rotate(matrix: List[List[int]]) -> None:
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            # TODO: swap matrix[i][j] and matrix[j][i] (transpose the upper triangle)
            pass
    for row in matrix:
        row.reverse()               # mirror each row left <-> right
