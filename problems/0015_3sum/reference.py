from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def threeSum(self, nums):
        nums.sort(); n = len(nums); out = []
        for i in range(n-2):
            if i and nums[i] == nums[i-1]: continue
            if nums[i] > 0: break
            lo, hi = i+1, n-1
            while lo < hi:
                s = nums[i]+nums[lo]+nums[hi]
                if s < 0: lo += 1
                elif s > 0: hi -= 1
                else:
                    out.append([nums[i],nums[lo],nums[hi]]); lo += 1; hi -= 1
                    while lo < hi and nums[lo] == nums[lo-1]: lo += 1
        return out
