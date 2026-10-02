from typing import List, Optional
from core.structures import ListNode, TreeNode


MOD = 1_000_000_007


def coin_change_ways(coins: List[int], amount: int) -> int:
    ways = [1] + [0] * amount
    for c in coins:
        for a in range(c, amount + 1):
            ways[a] = (ways[a] + ways[a - c]) % MOD
    return ways[amount]
