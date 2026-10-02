from typing import List, Optional
from core.structures import ListNode, TreeNode


def knapsack(weights: List[int], values: List[int], capacity: int) -> int:
    best = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):
            t = best[c - w] + v
            if t > best[c]:
                best[c] = t
    return best[capacity]
