from typing import List, Optional
from core.structures import ListNode, TreeNode


def coin_change(coins: List[int], amount: int) -> int:
    INF = amount + 1
    best = [0] + [INF] * amount
    for a in range(1, amount + 1):
        b = INF
        for c in coins:
            if c <= a and best[a - c] + 1 < b:
                b = best[a - c] + 1
        best[a] = b
    return best[amount] if best[amount] <= amount else -1
