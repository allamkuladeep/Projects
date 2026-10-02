from typing import List, Optional
from core.structures import ListNode, TreeNode
def find_the_city(n: int, edges: List[List[int]], threshold: int) -> int:
    INF = float("inf")
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        dist[u][v] = min(dist[u][v], w)
        dist[v][u] = min(dist[v][u], w)
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik == INF:
                continue
            di = dist[i]
            for j in range(n):
                if dik + dk[j] < di[j]:
                    di[j] = dik + dk[j]
    best, best_count = -1, INF
    for i in range(n):
        cnt = sum(1 for j in range(n) if j != i and dist[i][j] <= threshold)
        if cnt <= best_count:
            best, best_count = i, cnt
    return best
