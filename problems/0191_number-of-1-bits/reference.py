from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def hammingWeight(self, n):
        c = 0
        while n: n &= n-1; c += 1
        return c
