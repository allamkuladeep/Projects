from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def isValidSudoku(self, board):
        seen = set()
        for r in range(9):
            for c in range(9):
                d = board[r][c]
                if d == '.': continue
                for key in ((r, d, 'r'), (c, d, 'c'), (r//3*3 + c//3, d, 'b')):
                    if key in seen: return False
                    seen.add(key)
        return True
