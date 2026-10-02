from typing import List, Optional
from core.structures import ListNode, TreeNode


def calculate_signs(s: str) -> int:
    result, num, sign = 0, 0, 1
    stack = []
    for ch in s:
        if ch.isdigit():
            num = num * 10 + int(ch)
        elif ch in "+-":
            result += sign * num
            num, sign = 0, (1 if ch == "+" else -1)
        elif ch == "(":
            stack.append(result)
            stack.append(sign)
            result, sign = 0, 1
        elif ch == ")":
            result += sign * num
            num = 0
            result *= stack.pop()           # sign in front of the group
            result += stack.pop()           # result before the group
    return result + sign * num
