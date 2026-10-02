from typing import List, Optional
from core.structures import ListNode, TreeNode


def calculate(s: str) -> int:
    stack = []
    num, op = 0, "+"                # op = the operator before num
    for ch in s + "+":              # trailing '+' flushes the last number
        if ch.isdigit():
            num = num * 10 + int(ch)
        elif ch == " ":
            continue
        else:
            if op == "+":
                stack.append(num)
            elif op == "-":
                stack.append(-num)
            else:
                # TODO: '*' and '/' combine num with the term on top of the stack
                #       (division truncates toward zero)
                raise NotImplementedError("TODO: apply * or / to the top term")
            op, num = ch, 0
    return sum(stack)
