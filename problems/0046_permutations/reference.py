from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def permute(self, nums):
        out = []
        def bt(i):
            if i == len(nums): out.append(nums[:]); return
            for j in range(i, len(nums)):
                nums[i], nums[j] = nums[j], nums[i]; bt(i+1); nums[i], nums[j] = nums[j], nums[i]
        bt(0); return out
