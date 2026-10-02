from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def climbStairs(self, n):
        a, b = 1, 1
        for _ in range(n): a, b = b, a + b
        return a
