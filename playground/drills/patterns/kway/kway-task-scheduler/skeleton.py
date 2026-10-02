from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq
from collections import deque


def least_interval(tasks: List[str], n: int) -> int:
    count = {}
    for t in tasks:
        count[t] = count.get(t, 0) + 1
    heap = [-c for c in count.values()]         # max-heap of remaining copies
    heapq.heapify(heap)
    cool = deque()                              # (ready_time, -remaining), FIFO by ready_time
    time = 0
    while heap or cool:
        if not heap:
            time = max(time, cool[0][0])        # idle: jump to the next ready task
        while cool and cool[0][0] <= time:
            # TODO: move the ready task from cool back into the heap
            raise NotImplementedError("TODO: release a cooled-down task")
        c = heapq.heappop(heap) + 1             # run one copy in slot `time`
        time += 1
        if c:
            cool.append((time + n, c))
    return time
