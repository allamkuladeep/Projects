from typing import List, Optional
from collections import deque
from core.structures import ListNode, TreeNode


def topo_order(n: int, edges: List[List[int]]) -> List[int]:
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    q = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
            # TODO: decrement indeg[v] and enqueue v when it reaches 0
            raise NotImplementedError("TODO: relax edge u -> v")
    return order
