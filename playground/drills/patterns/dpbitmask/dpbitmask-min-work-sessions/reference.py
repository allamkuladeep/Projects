from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_sessions(tasks: List[int], session_time: int) -> int:
    n = len(tasks)
    INF = (n + 1, 0)
    best = [INF] * (1 << n)
    best[0] = (1, 0)
    for mask in range(1 << n):
        s, used = best[mask]
        for i in range(n):
            if mask >> i & 1:
                continue
            t = tasks[i]
            cand = (s, used + t) if used + t <= session_time else (s + 1, t)
            nm = mask | 1 << i
            if cand < best[nm]:
                best[nm] = cand
    return best[(1 << n) - 1][0]
