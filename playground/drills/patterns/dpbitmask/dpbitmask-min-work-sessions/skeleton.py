from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_sessions(tasks: List[int], session_time: int) -> int:
    n = len(tasks)
    INF = (n + 1, 0)
    best = [INF] * (1 << n)          # best[mask] = (sessions, hours used in the last session)
    best[0] = (1, 0)                 # one open, empty session
    for mask in range(1 << n):
        s, used = best[mask]
        for i in range(n):
            if mask >> i & 1:
                continue
            # TODO: candidate = (s, used + t) if it fits, else (s + 1, t); keep the smaller pair
            raise NotImplementedError("TODO: add task i to the schedule")
    return best[(1 << n) - 1][0]
