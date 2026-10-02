from typing import List, Optional
from core.structures import ListNode, TreeNode
def min_cost_connect_points(points: List[List[int]]) -> int:
    n = len(points)
    INF = float("inf")
    dist = [INF] * n
    dist[0] = 0
    in_tree = [False] * n
    total = 0
    for _ in range(n):
        u = min((d, i) for i, d in enumerate(dist) if not in_tree[i])[1]
        in_tree[u] = True
        total += dist[u]
        ux, uy = points[u]
        for v in range(n):
            if not in_tree[v]:
                d = abs(points[v][0] - ux) + abs(points[v][1] - uy)
                if d < dist[v]:
                    dist[v] = d
    return total
