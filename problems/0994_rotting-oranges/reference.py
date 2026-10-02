from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from collections import deque
class Solution:
    def orangesRotting(self, grid):
        m, n = len(grid), len(grid[0]); q = deque(); fresh = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2: q.append((i, j))
                elif grid[i][j] == 1: fresh += 1
        t = 0
        while q and fresh:
            for _ in range(len(q)):
                x, y = q.popleft()
                for a, b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                    if 0 <= a < m and 0 <= b < n and grid[a][b] == 1:
                        grid[a][b] = 2; fresh -= 1; q.append((a, b))
            t += 1
        return -1 if fresh else t
