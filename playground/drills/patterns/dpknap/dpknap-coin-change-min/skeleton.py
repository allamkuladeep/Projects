from typing import List, Optional
from core.structures import ListNode, TreeNode


def coin_change(coins: List[int], amount: int) -> int:
    INF = amount + 1                      # more coins than any real answer
    best = [0] + [INF] * amount           # best[a] = fewest coins for amount a
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                # TODO: best[a] may improve to best[a - c] + 1
                raise NotImplementedError("TODO: relax best[a] with coin c")
    return best[amount] if best[amount] <= amount else -1
