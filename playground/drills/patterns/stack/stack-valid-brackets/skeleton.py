from typing import List, Optional
from core.structures import ListNode, TreeNode


def is_valid(s: str) -> bool:
    match = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in match:
            # TODO: the top of the stack must be match[ch]; pop it or report failure
            raise NotImplementedError("TODO: check and pop the matching opener")
        else:
            stack.append(ch)
    return not stack
