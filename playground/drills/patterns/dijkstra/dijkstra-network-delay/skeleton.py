from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    adj = [[] for _ in range(n + 1)]
    for u, v, w in times:
        adj[u].append((v, w))
    INF = float("inf")
    dist = [INF] * (n + 1)
    dist[k] = 0
    heap = [(0, k)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue                    # stale entry
        for v, w in adj[u]:
            # TODO: relax u -> v: if d + w improves dist[v], store it and push (d + w, v)
            raise NotImplementedError("TODO: relax the edge")
    best = max(dist[1:])
    return best if best < INF else -1
