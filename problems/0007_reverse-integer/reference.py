from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def reverse(self, x):
        sign = -1 if x < 0 else 1; x = abs(x); rev = 0; LIMIT = 2**31 - 1
        while x:
            x, d = divmod(x, 10)
            if rev > (LIMIT - d)//10: return 0
            rev = rev*10 + d
        rev *= sign
        return rev if -2**31 <= rev <= LIMIT else 0
