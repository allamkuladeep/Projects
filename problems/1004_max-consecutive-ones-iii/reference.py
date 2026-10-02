from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def longestOnes(self, nums, k):
        l = zeros = best = 0
        for r, x in enumerate(nums):
            zeros += x == 0
            while zeros > k:
                zeros -= nums[l] == 0; l += 1
            best = max(best, r - l + 1)
        return best
