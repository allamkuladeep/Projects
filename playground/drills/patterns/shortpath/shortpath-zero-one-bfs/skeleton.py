from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def minimum_obstacles(grid: List[List[int]]) -> int:
    R, C = len(grid), len(grid[0])
    INF = float("inf")
    dist = [[INF] * C for _ in range(R)]
    dist[0][0] = 0
    dq = deque([(0, 0)])
    while dq:
        r, c = dq.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < R and 0 <= nc < C:
                # TODO: w = grid[nr][nc]; if it improves dist, update and push front (w == 0) or back (w == 1)
                raise NotImplementedError("TODO: 0-1 BFS relaxation")
    return dist[R - 1][C - 1]
