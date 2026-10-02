from typing import List, Optional
from core.structures import ListNode, TreeNode
def min_cost_connect_points(points: List[List[int]]) -> int:
    n = len(points)
    INF = float("inf")
    dist = [INF] * n                # cheapest edge from the tree to each point
    dist[0] = 0
    in_tree = [False] * n
    total = 0
    for _ in range(n):
        u = min((d, i) for i, d in enumerate(dist) if not in_tree[i])[1]
        in_tree[u] = True
        total += dist[u]
        for v in range(n):
            if not in_tree[v]:
                # TODO: lower dist[v] to the Manhattan distance from u when that is cheaper
                raise NotImplementedError("TODO: update dist[v] through u")
    return total
