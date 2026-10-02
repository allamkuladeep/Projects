from typing import List, Optional
from core.structures import ListNode, TreeNode
def max_profit(prices: List[int]) -> int:
    lowest = None           # cheapest price seen so far
    best = 0
    for p in prices:
        # TODO: update best with the profit of selling at p after buying at lowest
        if lowest is None or p < lowest:
            lowest = p
    return best
