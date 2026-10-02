from typing import List, Optional
from core.structures import ListNode, TreeNode


def max_profit(prices: List[int]) -> int:
    hold, sold, rest = float("-inf"), 0, 0     # states at the end of the previous day
    for p in prices:
        # TODO: new hold = max(hold, rest - p); new sold = hold + p; new rest = max(rest, sold)
        raise NotImplementedError("TODO: advance the three states by one day")
    return max(sold, rest)
