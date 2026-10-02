from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def calculate(self, s):
        st = []; num = 0; op = '+'
        for i, ch in enumerate(s):
            if ch.isdigit(): num = num*10 + int(ch)
            if (not ch.isdigit() and ch != ' ') or i == len(s)-1:
                if op == '+': st.append(num)
                elif op == '-': st.append(-num)
                elif op == '*': st.append(st.pop()*num)
                else: st.append(int(st.pop()/num))
                op = ch; num = 0
        return sum(st)
