from typing import List, Optional
from core.structures import ListNode, TreeNode
def has_negative_cycle(n: int, edges: List[List[int]]) -> bool:
    dist = [0] * n                  # virtual source at distance 0 to every node
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            return False
    return any(dist[u] + w < dist[v] for u, v, w in edges)
