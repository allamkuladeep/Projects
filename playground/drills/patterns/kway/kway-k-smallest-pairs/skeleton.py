from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def k_smallest_pairs(nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
    heap = [(nums1[i] + nums2[0], i, 0) for i in range(min(k, len(nums1)))]
    heapq.heapify(heap)
    out = []
    while len(out) < k:
        s, i, j = heapq.heappop(heap)
        out.append([nums1[i], nums2[j]])
        # TODO: push the next candidate from row i (index j + 1), if it exists
        pass
    return out
