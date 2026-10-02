from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def maxProfit(self, prices):
        lo = prices[0]; best = 0
        for p in prices:
            best = max(best, p - lo); lo = min(lo, p)
        return best
