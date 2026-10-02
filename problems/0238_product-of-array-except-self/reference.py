from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def productExceptSelf(self, nums):
        n = len(nums); out = [1]*n
        for i in range(1, n): out[i] = out[i-1]*nums[i-1]
        suf = 1
        for i in range(n-1, -1, -1):
            out[i] *= suf; suf *= nums[i]
        return out
