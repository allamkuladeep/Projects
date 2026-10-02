from typing import List, Optional
from core.structures import ListNode, TreeNode


def max_profit_k(k: int, prices: List[int]) -> int:
    n = len(prices)
    if k == 0 or n < 2:
        return 0
    if k >= n // 2:
        return sum(max(0, prices[i + 1] - prices[i]) for i in range(n - 1))
    NEG = float("-inf")
    buy = [NEG] * (k + 1)
    sell = [0] * (k + 1)
    for p in prices:
        for j in range(1, k + 1):
            b = sell[j - 1] - p
            if b > buy[j]:
                buy[j] = b
            s = buy[j] + p
            if s > sell[j]:
                sell[j] = s
    return int(max(sell))
