from typing import List, Optional
from core.structures import ListNode, TreeNode
def bellman_ford(n: int, edges: List[List[int]], src: int) -> List[Optional[int]]:
    INF = float("inf")
    dist = [INF] * n
    dist[src] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            # TODO: relax u -> v when u is reachable and dist[u] + w is smaller; set changed
            raise NotImplementedError("TODO: relax the edge")
        if not changed:
            break
    return [d if d != INF else None for d in dist]
