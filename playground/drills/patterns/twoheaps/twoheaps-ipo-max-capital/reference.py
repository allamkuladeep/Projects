from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def find_maximized_capital(k: int, w: int, profits: List[int], capital: List[int]) -> int:
    locked = list(zip(capital, profits))
    heapq.heapify(locked)
    avail = []
    for _ in range(k):
        while locked and locked[0][0] <= w:
            c, p = heapq.heappop(locked)
            heapq.heappush(avail, -p)
        if not avail:
            break
        w -= heapq.heappop(avail)
    return w
