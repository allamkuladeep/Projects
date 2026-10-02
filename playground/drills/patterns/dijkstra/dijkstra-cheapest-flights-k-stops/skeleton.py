from typing import List, Optional
from core.structures import ListNode, TreeNode
def find_cheapest_price(n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
    INF = float("inf")
    dist = [INF] * n
    dist[src] = 0
    for _ in range(k + 1):
        nxt = dist[:]                   # relax from last round's values only
        for u, v, w in flights:
            # TODO: if dist[u] + w beats nxt[v], update nxt[v]
            raise NotImplementedError("TODO: relax u -> v using dist, writing into nxt")
        dist = nxt
    return dist[dst] if dist[dst] < INF else -1
