from typing import List, Optional
from core.structures import ListNode, TreeNode


def largest_rectangle(heights: List[int]) -> int:
    stack = []                          # indices with increasing heights
    best = 0
    for i, h in enumerate(heights + [0]):   # sentinel 0 flushes the stack
        while stack and heights[stack[-1]] >= h:
            j = stack.pop()
            left = stack[-1] if stack else -1
            best = max(best, heights[j] * (i - left - 1))
        stack.append(i)
    return best
