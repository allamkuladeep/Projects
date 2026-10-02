from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def kth_largest(nums: List[int], k: int) -> int:
    heap = []
    for x in nums:
        if len(heap) < k:
            heapq.heappush(heap, x)
        elif x > heap[0]:
            heapq.heapreplace(heap, x)      # pop the smallest, push x, one sift
    return heap[0]
