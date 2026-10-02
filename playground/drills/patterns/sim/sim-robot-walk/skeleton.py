from typing import List, Optional
from core.structures import ListNode, TreeNode
DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]     # N, E, S, W (clockwise)
def robot_sim(commands: List[int], obstacles: List[List[int]]) -> int:
    blocked = set(map(tuple, obstacles))
    x = y = best = 0
    d = 0
    for c in commands:
        if c == -2:
            # TODO: turn left 90 degrees
            pass
        elif c == -1:
            # TODO: turn right 90 degrees
            pass
        else:
            dx, dy = DIRS[d]
            for _ in range(c):
                if (x + dx, y + dy) in blocked:
                    break
                x, y = x + dx, y + dy
            best = max(best, x * x + y * y)
    return best
