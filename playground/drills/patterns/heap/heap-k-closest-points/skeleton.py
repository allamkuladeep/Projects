from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def k_closest(points: List[List[int]], k: int) -> List[List[int]]:
    heap = []                                   # negated keys: heap[0] is the worst point kept
    for x, y in points:
        key = (-(x * x + y * y), -x, -y)
        if len(heap) < k:
            heapq.heappush(heap, key)
        elif key > heap[0]:
            # TODO: the new point is closer than the worst kept one -- swap it in
            raise NotImplementedError("TODO: replace the heap root")
    # TODO: un-negate the keys, sort ascending by (dist, x, y), and return [x, y] pairs
    return []
