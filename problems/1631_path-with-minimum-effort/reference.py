from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

import heapq
class Solution:
    def minimumEffortPath(self, heights):
        m, n = len(heights), len(heights[0]); INF = float('inf')
        dist = [[INF]*n for _ in range(m)]; dist[0][0] = 0; h = [(0, 0, 0)]
        while h:
            d, x, y = heapq.heappop(h)
            if (x, y) == (m-1, n-1): return d
            if d > dist[x][y]: continue
            for a, b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if 0 <= a < m and 0 <= b < n:
                    nd = max(d, abs(heights[a][b]-heights[x][y]))
                    if nd < dist[a][b]: dist[a][b] = nd; heapq.heappush(h, (nd, a, b))
        return 0
