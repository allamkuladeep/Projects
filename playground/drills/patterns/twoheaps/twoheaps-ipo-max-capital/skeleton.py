from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def find_maximized_capital(k: int, w: int, profits: List[int], capital: List[int]) -> int:
    locked = list(zip(capital, profits))        # min-heap by required capital
    heapq.heapify(locked)
    avail = []                                  # max-heap of profits (negated)
    for _ in range(k):
        while locked and locked[0][0] <= w:
            c, p = heapq.heappop(locked)
            heapq.heappush(avail, -p)
        # TODO: stop if nothing is affordable; otherwise take the most profitable project into w
        raise NotImplementedError("TODO: pick the best available project")
    return w
