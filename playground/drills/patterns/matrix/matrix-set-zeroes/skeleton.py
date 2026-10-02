from typing import List, Optional
from core.structures import ListNode, TreeNode
def set_zeroes(matrix: List[List[int]]) -> None:
    if not matrix:
        return
    m, n = len(matrix), len(matrix[0])
    row0 = any(matrix[0][j] == 0 for j in range(n))     # does row 0 itself need zeroing?
    col0 = any(matrix[i][0] == 0 for i in range(m))     # does column 0 itself need zeroing?
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][j] == 0:
                # TODO: mark row i and column j in the marker column / marker row
                pass
    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0
    if row0:
        for j in range(n):
            matrix[0][j] = 0
    if col0:
        for i in range(m):
            matrix[i][0] = 0
