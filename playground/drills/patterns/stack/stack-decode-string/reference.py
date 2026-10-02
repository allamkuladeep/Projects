from typing import List, Optional
from core.structures import ListNode, TreeNode


def decode_string(s: str) -> str:
    stack = []          # (prefix built before '[', repeat count)
    cur, k = [], 0
    for ch in s:
        if ch.isdigit():
            k = k * 10 + int(ch)
        elif ch == "[":
            stack.append(("".join(cur), k))
            cur, k = [], 0
        elif ch == "]":
            prefix, count = stack.pop()
            cur = [prefix + "".join(cur) * count]
        else:
            cur.append(ch)
    return "".join(cur)
