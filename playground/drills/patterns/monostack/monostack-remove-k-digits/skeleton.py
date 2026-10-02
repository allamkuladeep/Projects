from typing import List, Optional
from core.structures import ListNode, TreeNode


def remove_k_digits(num: str, k: int) -> str:
    stack = []
    for d in num:
        while k > 0 and stack and stack[-1] > d:
            # TODO: drop the bigger digit on top and spend one removal
            raise NotImplementedError("TODO: pop the top digit and decrement k")
        stack.append(d)
    if k:
        stack = stack[:-k]          # leftover removals come off the end
    return "".join(stack).lstrip("0") or "0"
