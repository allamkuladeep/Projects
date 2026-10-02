from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def shortest_path_binary_matrix(grid: List[List[int]]) -> int:
    n = len(grid)
    if grid[0][0] or grid[n - 1][n - 1]:
        return -1
    dist = [[0] * n for _ in range(n)]
    dist[0][0] = 1
    q = deque([(0, 0)])
    while q:
        r, c = q.popleft()
        if (r, c) == (n - 1, n - 1):
            return dist[r][c]
        # TODO: visit the 8 neighbours that are open and unvisited (dist == 0), set their distance, enqueue
        raise NotImplementedError("TODO: expand (r, c) in 8 directions")
    return -1
