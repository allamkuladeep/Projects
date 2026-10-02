from typing import List, Optional
from core.structures import ListNode, TreeNode
DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
def robot_sim(commands: List[int], obstacles: List[List[int]]) -> int:
    blocked = set(map(tuple, obstacles))
    x = y = best = 0
    d = 0
    for c in commands:
        if c == -2:
            d = (d + 3) % 4
        elif c == -1:
            d = (d + 1) % 4
        else:
            dx, dy = DIRS[d]
            for _ in range(c):
                if (x + dx, y + dy) in blocked:
                    break
                x, y = x + dx, y + dy
            best = max(best, x * x + y * y)
    return best
