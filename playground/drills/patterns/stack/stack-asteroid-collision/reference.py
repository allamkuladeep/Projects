from typing import List, Optional
from core.structures import ListNode, TreeNode


def asteroid_collision(asteroids: List[int]) -> List[int]:
    stack = []
    for a in asteroids:
        alive = True
        while alive and a < 0 and stack and stack[-1] > 0:
            if stack[-1] < -a:
                stack.pop()             # the top explodes, a keeps flying
            elif stack[-1] == -a:
                stack.pop()             # both explode
                alive = False
            else:
                alive = False           # a explodes
        if alive:
            stack.append(a)
    return stack
