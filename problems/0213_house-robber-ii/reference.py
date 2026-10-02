from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def rob(self, nums):
        def lin(a):
            p = c = 0
            for x in a: p, c = c, max(c, p + x)
            return c
        return nums[0] if len(nums) == 1 else max(lin(nums[1:]), lin(nums[:-1]))
