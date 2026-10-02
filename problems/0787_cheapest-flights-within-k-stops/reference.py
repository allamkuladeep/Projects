from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def findCheapestPrice(self, n, flights, src, dst, k):
        INF = float('inf'); dist = [INF]*n; dist[src] = 0
        for _ in range(k+1):
            nd = dist[:]
            for u, v, w in flights:
                if dist[u] + w < nd[v]: nd[v] = dist[u] + w
            dist = nd
        return -1 if dist[dst] == INF else dist[dst]
