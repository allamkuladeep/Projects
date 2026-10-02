from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def subsets(self, nums):
        out = []; cur = []
        def bt(i):
            out.append(cur[:])
            for j in range(i, len(nums)):
                cur.append(nums[j]); bt(j+1); cur.pop()
        bt(0); return out
