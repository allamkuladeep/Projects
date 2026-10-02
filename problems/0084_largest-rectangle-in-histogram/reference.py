from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def largestRectangleArea(self, heights):
        st = []; best = 0
        for i, h in enumerate(heights + [0]):
            while st and heights[st[-1]] >= h:
                top = heights[st.pop()]
                w = i if not st else i - st[-1] - 1
                best = max(best, top * w)
            st.append(i)
        return best
