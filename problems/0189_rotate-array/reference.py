from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def rotate(self, nums, k):
        n = len(nums); k %= n
        def rev(i, j):
            while i < j: nums[i], nums[j] = nums[j], nums[i]; i += 1; j -= 1
        rev(0, n-1); rev(0, k-1); rev(k, n-1)
