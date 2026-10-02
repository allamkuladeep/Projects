from typing import List, Optional
from core.structures import ListNode, TreeNode


def _tdiv(a: int, b: int) -> int:
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b > 0) else -q


def calculate_full(s: str) -> int:
    s = s.replace(" ", "")

    def evaluate(i):
        """Evaluate from s[i] to the matching ')' or the end -> (value, index after it)."""
        stack = []
        num, op = 0, "+"
        while i <= len(s):
            ch = s[i] if i < len(s) else ")"
            if ch.isdigit():
                num = num * 10 + int(ch)
                i += 1
                continue
            if ch == "(":
                num, i = evaluate(i + 1)
                continue
            if op == "+":
                stack.append(num)
            elif op == "-":
                stack.append(-num)
            elif op == "*":
                stack.append(stack.pop() * num)
            else:
                stack.append(_tdiv(stack.pop(), num))
            if ch == ")":
                return sum(stack), i + 1
            op, num = ch, 0
            i += 1
        return sum(stack), i

    return evaluate(0)[0]
