from typing import List, Optional
from core.structures import ListNode, TreeNode
from math import gcd
def _key(dx: int, dy: int):
    g = gcd(abs(dx), abs(dy))
    dx, dy = dx // g, dy // g
    if dx < 0 or (dx == 0 and dy < 0):
        dx, dy = -dx, -dy
    return (dx, dy)
def max_points(points: List[List[int]]) -> int:
    n = len(points)
    if n <= 2:
        return n
    best = 0
    for i in range(n):
        counts = {}
        for j in range(i + 1, n):
            k = _key(points[j][0] - points[i][0], points[j][1] - points[i][1])
            counts[k] = counts.get(k, 0) + 1
        if counts:
            best = max(best, max(counts.values()) + 1)
    return best
