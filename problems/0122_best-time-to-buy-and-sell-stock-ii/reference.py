from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def maxProfit(self, prices):
        return sum(max(0, b - a) for a, b in zip(prices, prices[1:]))
