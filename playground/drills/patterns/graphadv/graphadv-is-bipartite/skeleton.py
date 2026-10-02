from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def is_bipartite(graph: List[List[int]]) -> bool:
    n = len(graph)
    color = [-1] * n
    for s in range(n):
        if color[s] != -1:
            continue
        color[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in graph[u]:
                # TODO: uncoloured -> give the opposite colour and enqueue; same colour -> return False
                raise NotImplementedError("TODO: colour or reject the edge u - v")
    return True
