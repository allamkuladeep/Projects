from typing import List, Optional
from core.structures import ListNode, TreeNode


def tsp(dist: List[List[int]]) -> int:
    n = len(dist)
    if n == 1:
        return 0
    INF = float("inf")
    full = (1 << n) - 1
    dp = [[INF] * n for _ in range(1 << n)]
    dp[1][0] = 0                               # at city 0, only city 0 visited
    for mask in range(1, 1 << n):
        if not mask & 1:
            continue                           # every path starts at city 0
        for j in range(n):
            cur = dp[mask][j]
            if cur == INF:
                continue
            for k in range(n):
                if not mask >> k & 1:
                    # TODO: relax dp[mask | 1 << k][k] with cur + dist[j][k]
                    raise NotImplementedError("TODO: extend the path to city k")
    return int(min(dp[full][j] + dist[j][0] for j in range(1, n)))
