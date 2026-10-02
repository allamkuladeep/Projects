from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def minRemoveToMakeValid(self, s):
        s = list(s); st = []
        for i, ch in enumerate(s):
            if ch == '(': st.append(i)
            elif ch == ')':
                if st: st.pop()
                else: s[i] = ''
        for i in st: s[i] = ''
        return ''.join(s)
