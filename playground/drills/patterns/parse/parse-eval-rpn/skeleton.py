from typing import List, Optional
from core.structures import ListNode, TreeNode


def eval_rpn(tokens: List[str]) -> int:
    stack = []
    for t in tokens:
        if t in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()
            # TODO: push a <t> b (division truncates toward zero)
            raise NotImplementedError("TODO: apply the operator")
        else:
            stack.append(int(t))
    return stack[-1]
