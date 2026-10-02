from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def moveZeroes(self, nums):
        w = 0
        for r in range(len(nums)):
            if nums[r] != 0:
                nums[w], nums[r] = nums[r], nums[w]; w += 1
