from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def find_order(num_courses: int, prerequisites: List[List[int]]) -> List[int]:
    adj = [[] for _ in range(num_courses)]
    indeg = [0] * num_courses
    for a, b in prerequisites:
        adj[b].append(a)
        indeg[a] += 1
    q = deque(i for i in range(num_courses) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
            # TODO: one prerequisite of v is done; enqueue v once it has none left
            raise NotImplementedError("TODO: indeg[v] -= 1; enqueue v when it reaches 0")
    # TODO: decide between a full order and [] (cycle)
    return order
