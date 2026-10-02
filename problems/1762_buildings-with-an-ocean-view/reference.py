from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def findBuildings(self, heights):
        out = []; mx = -1
        for i in range(len(heights)-1, -1, -1):
            if heights[i] > mx: out.append(i); mx = heights[i]
        return out[::-1]
