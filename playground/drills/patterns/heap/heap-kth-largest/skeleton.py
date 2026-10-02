from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def kth_largest(nums: List[int], k: int) -> int:
    heap = []                       # min-heap holding the k largest values seen so far
    for x in nums:
        if len(heap) < k:
            heapq.heappush(heap, x)
        elif x > heap[0]:
            # TODO: x beats the smallest kept value -- swap it in with one heapq call
            raise NotImplementedError("TODO: replace heap[0] with x")
    return heap[0]
