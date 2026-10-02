from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def k_closest(points: List[List[int]], k: int) -> List[List[int]]:
    heap = []
    for x, y in points:
        key = (-(x * x + y * y), -x, -y)
        if len(heap) < k:
            heapq.heappush(heap, key)
        elif key > heap[0]:
            heapq.heapreplace(heap, key)
    best = sorted((-nd, -nx, -ny) for nd, nx, ny in heap)
    return [[x, y] for _, x, y in best]
