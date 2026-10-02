from typing import List, Optional
from core.structures import ListNode, TreeNode
def max_profit(prices: List[int]) -> int:
    lowest = None
    best = 0
    for p in prices:
        if lowest is not None and p - lowest > best:
            best = p - lowest
        if lowest is None or p < lowest:
            lowest = p
    return best
