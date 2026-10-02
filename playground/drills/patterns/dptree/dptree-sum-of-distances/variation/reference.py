from typing import List, Optional
from core.structures import ListNode, TreeNode


def farthest_distances(n: int, edges: List[List[int]]) -> List[int]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    parent = [-1] * n
    order, seen = [0], [False] * n
    seen[0] = True
    for u in order:
        for w in adj[u]:
            if not seen[w]:
                seen[w] = True
                parent[w] = u
                order.append(w)
    best1 = [0] * n                # largest downward height
    best2 = [0] * n                # second largest, via a different child
    via = [-1] * n                 # child that gives best1
    for u in reversed(order):
        p = parent[u]
        if p >= 0:
            h = best1[u] + 1
            if h > best1[p]:
                best2[p], best1[p], via[p] = best1[p], h, u
            elif h > best2[p]:
                best2[p] = h
    up = [0] * n
    for u in order[1:]:
        p = parent[u]
        side = best2[p] if via[p] == u else best1[p]
        up[u] = 1 + max(up[p], side)
    return [max(best1[v], up[v]) for v in range(n)]
