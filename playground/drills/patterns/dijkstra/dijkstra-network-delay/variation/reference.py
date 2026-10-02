from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def max_probability(n: int, edges: List[List[int]], succ_prob: List[float], start: int, end: int) -> float:
    adj = [[] for _ in range(n)]
    for (a, b), p in zip(edges, succ_prob):
        adj[a].append((b, p))
        adj[b].append((a, p))
    best = [0.0] * n
    best[start] = 1.0
    heap = [(-1.0, start)]
    while heap:
        negp, u = heapq.heappop(heap)
        p = -negp
        if u == end:
            return p
        if p < best[u]:
            continue
        for v, w in adj[u]:
            if p * w > best[v]:
                best[v] = p * w
                heapq.heappush(heap, (-best[v], v))
    return 0.0
