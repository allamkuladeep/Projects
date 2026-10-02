from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def spiralOrder(self, matrix):
        out = []; t, b, l, r = 0, len(matrix)-1, 0, len(matrix[0])-1
        while t <= b and l <= r:
            for j in range(l, r+1): out.append(matrix[t][j])
            t += 1
            for i in range(t, b+1): out.append(matrix[i][r])
            r -= 1
            if t <= b:
                for j in range(r, l-1, -1): out.append(matrix[b][j])
                b -= 1
            if l <= r:
                for i in range(b, t-1, -1): out.append(matrix[i][l])
                l += 1
        return out
