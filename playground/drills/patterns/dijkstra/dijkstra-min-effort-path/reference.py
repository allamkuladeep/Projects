from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def minimum_effort_path(heights: List[List[int]]) -> int:
    R, C = len(heights), len(heights[0])
    INF = float("inf")
    effort = [[INF] * C for _ in range(R)]
    effort[0][0] = 0
    heap = [(0, 0, 0)]
    while heap:
        e, r, c = heapq.heappop(heap)
        if (r, c) == (R - 1, C - 1):
            return e
        if e > effort[r][c]:
            continue
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < R and 0 <= nc < C:
                cand = max(e, abs(heights[nr][nc] - heights[r][c]))
                if cand < effort[nr][nc]:
                    effort[nr][nc] = cand
                    heapq.heappush(heap, (cand, nr, nc))
    return 0
