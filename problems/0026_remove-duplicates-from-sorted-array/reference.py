from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def removeDuplicates(self, nums):
        w = 0
        for x in nums:
            if w == 0 or nums[w-1] != x: nums[w] = x; w += 1
        return w
