from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def merge_k_sorted(lists: List[List[int]]) -> List[int]:
    heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]     # (value, list index, position)
    heapq.heapify(heap)
    out = []
    while heap:
        val, i, j = heapq.heappop(heap)
        out.append(val)
        # TODO: push the next element of list i, if it has one
        pass
    return out
