from typing import List, Optional
from core.structures import ListNode, TreeNode
def all_pairs(n: int, edges: List[List[int]]) -> List[List[Optional[int]]]:
    INF = float("inf")
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
    for k in range(n):
        for i in range(n):
            for j in range(n):
                # TODO: allow k as an intermediate: dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
                raise NotImplementedError("TODO: Floyd-Warshall relaxation")
    return [[d if d != INF else None for d in row] for row in dist]
