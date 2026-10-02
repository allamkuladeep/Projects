from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def maxSubArray(self, nums):
        cur = best = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x); best = max(best, cur)
        return best
