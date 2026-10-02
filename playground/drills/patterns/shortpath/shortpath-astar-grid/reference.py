from typing import List, Optional
from core.structures import ListNode, TreeNode
import heapq


def astar_path(grid: List[List[int]], start: List[int], goal: List[int]) -> List[List[int]]:
    R, C = len(grid), len(grid[0])
    s, t = tuple(start), tuple(goal)

    def h(cell):
        return abs(cell[0] - t[0]) + abs(cell[1] - t[1])

    g = {s: 0}
    parent = {s: None}
    heap = [(h(s), 0, s)]
    while heap:
        f, d, cell = heapq.heappop(heap)
        if d > g[cell]:
            continue
        if cell == t:
            path = []
            while cell is not None:
                path.append(list(cell))
                cell = parent[cell]
            return path[::-1]
        r, c = cell
        for nxt in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nxt[0] < R and 0 <= nxt[1] < C and grid[nxt[0]][nxt[1]] == 0:
                nd = d + 1
                if nd < g.get(nxt, float("inf")):
                    g[nxt] = nd
                    parent[nxt] = cell
                    heapq.heappush(heap, (nd + h(nxt), nd, nxt))
    return []
