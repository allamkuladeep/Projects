from typing import List, Optional
from core.structures import ListNode, TreeNode
def bellman_ford(n: int, edges: List[List[int]], src: int) -> List[Optional[int]]:
    INF = float("inf")
    dist = [INF] * n
    dist[src] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break
    return [d if d != INF else None for d in dist]
