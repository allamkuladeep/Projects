from typing import List, Optional
from core.structures import ListNode, TreeNode


def shortest_hamiltonian_path(dist: List[List[int]]) -> int:
    n = len(dist)
    INF = float("inf")
    full = (1 << n) - 1
    dp = [[INF] * n for _ in range(1 << n)]
    for i in range(n):
        dp[1 << i][i] = 0
    for mask in range(1, 1 << n):
        row = dp[mask]
        free = [k for k in range(n) if not mask >> k & 1]
        if not free:
            continue
        for j in range(n):
            cur = row[j]
            if cur == INF:
                continue
            dj = dist[j]
            for k in free:
                nxt = dp[mask | 1 << k]
                c = cur + dj[k]
                if c < nxt[k]:
                    nxt[k] = c
    return int(min(dp[full]))
