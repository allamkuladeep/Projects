from typing import List, Optional
from core.structures import ListNode, TreeNode
DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
def is_robot_bounded(instructions: str) -> bool:
    x = y = d = 0
    for ch in instructions:
        if ch == "G":
            x, y = x + DIRS[d][0], y + DIRS[d][1]
        elif ch == "L":
            d = (d + 3) % 4
        else:
            d = (d + 1) % 4
    return (x, y) == (0, 0) or d != 0
