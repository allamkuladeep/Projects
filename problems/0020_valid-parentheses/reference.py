from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def isValid(self, s):
        m = {')':'(', ']':'[', '}':'{'}; st = []
        for ch in s:
            if ch in m:
                if not st or st.pop() != m[ch]: return False
            else: st.append(ch)
        return not st
