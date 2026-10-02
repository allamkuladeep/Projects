from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    count = {}
    for x in nums:
        count[x] = count.get(x, 0) + 1
    heap = []
    for v, c in count.items():
        heapq.heappush(heap, (c, -v))
        if len(heap) > k:
            heapq.heappop(heap)
    heap.sort(reverse=True)             # count desc; on ties -v desc, i.e. value asc
    return [-nv for _, nv in heap]
