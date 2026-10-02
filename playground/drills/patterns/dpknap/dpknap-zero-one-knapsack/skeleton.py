from typing import List, Optional
from core.structures import ListNode, TreeNode


def knapsack(weights: List[int], values: List[int], capacity: int) -> int:
    best = [0] * (capacity + 1)           # best[c] = best value within weight c
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):   # reverse: each item used once
            # TODO: best[c] may improve by taking this item on top of best[c - w]
            raise NotImplementedError("TODO: relax best[c] with the current item")
    return best[capacity]
