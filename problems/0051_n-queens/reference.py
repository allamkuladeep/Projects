from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def solveNQueens(self, n):
        out = []; cols = set(); d1 = set(); d2 = set(); pos = []
        def bt(r):
            if r == n:
                out.append(['.'*c + 'Q' + '.'*(n-c-1) for c in pos]); return
            for c in range(n):
                if c in cols or r-c in d1 or r+c in d2: continue
                cols.add(c); d1.add(r-c); d2.add(r+c); pos.append(c)
                bt(r+1)
                cols.remove(c); d1.remove(r-c); d2.remove(r+c); pos.pop()
        bt(0); return out
