from typing import List, Optional
from core.structures import ListNode, TreeNode


def asteroid_collision(asteroids: List[int]) -> List[int]:
    stack = []
    for a in asteroids:
        alive = True
        while alive and a < 0 and stack and stack[-1] > 0:
            # TODO: compare stack[-1] with -a: pop the smaller top, destroy both on a tie,
            #       or mark a as destroyed (alive = False) when the top is bigger
            raise NotImplementedError("TODO: resolve one collision")
        if alive:
            stack.append(a)
    return stack
