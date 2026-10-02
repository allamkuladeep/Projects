from typing import List, Optional
from core.structures import ListNode, TreeNode


def largest_rectangle(heights: List[int]) -> int:
    stack = []                          # indices with increasing heights
    best = 0
    for i, h in enumerate(heights + [0]):   # sentinel 0 flushes the stack
        while stack and heights[stack[-1]] >= h:
            j = stack.pop()
            # TODO: bar j spans from the new top (exclusive) to i (exclusive); update best
            raise NotImplementedError("TODO: compute the width for bar j")
        stack.append(i)
    return best
