from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    count = {}
    for x in nums:
        count[x] = count.get(x, 0) + 1
    heap = []                           # min-heap of (count, -value): root = weakest candidate
    for v, c in count.items():
        heapq.heappush(heap, (c, -v))
        if len(heap) > k:
            # TODO: drop the weakest candidate so only k remain
            pass
    # TODO: order the survivors by count desc, value asc, and return just the values
    return []
