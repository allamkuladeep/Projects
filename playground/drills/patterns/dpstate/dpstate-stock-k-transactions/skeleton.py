from typing import List, Optional
from core.structures import ListNode, TreeNode


def max_profit_k(k: int, prices: List[int]) -> int:
    if k == 0 or not prices:
        return 0
    NEG = float("-inf")
    buy = [NEG] * (k + 1)       # buy[j]: best balance holding a share after the j-th buy
    sell = [0] * (k + 1)        # sell[j]: best balance after the j-th sell (sell[0] = 0)
    for p in prices:
        for j in range(1, k + 1):
            # TODO: buy[j] from sell[j-1] - p; sell[j] from buy[j] + p (keep the better of old and new)
            raise NotImplementedError("TODO: update transaction j for price p")
    return max(sell)
