from typing import List, Optional
from core.structures import ListNode, TreeNode
def submatrix_sums(matrix: List[List[int]], queries: List[List[int]]) -> List[int]:
    m, n = len(matrix), len(matrix[0])
    P = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(n):
            P[i + 1][j + 1] = matrix[i][j] + P[i][j + 1] + P[i + 1][j] - P[i][j]
    out = []
    for r1, c1, r2, c2 in queries:
        out.append(P[r2 + 1][c2 + 1] - P[r1][c2 + 1] - P[r2 + 1][c1] + P[r1][c1])
    return out
