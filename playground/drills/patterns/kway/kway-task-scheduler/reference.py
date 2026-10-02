from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq
from collections import deque


def least_interval(tasks: List[str], n: int) -> int:
    count = {}
    for t in tasks:
        count[t] = count.get(t, 0) + 1
    heap = [-c for c in count.values()]
    heapq.heapify(heap)
    cool = deque()
    time = 0
    while heap or cool:
        if not heap:
            time = max(time, cool[0][0])
        while cool and cool[0][0] <= time:
            heapq.heappush(heap, cool.popleft()[1])
        c = heapq.heappop(heap) + 1
        time += 1
        if c:
            cool.append((time + n, c))
    return time
