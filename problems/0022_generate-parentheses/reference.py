from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def generateParenthesis(self, n):
        out = []
        def bt(s, o, c):
            if len(s) == 2*n: out.append(s); return
            if o < n: bt(s+'(', o+1, c)
            if c < o: bt(s+')', o, c+1)
        bt('', 0, 0); return out
