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
            # TODO: pop (prefix, count) and make cur = prefix + count * cur
            raise NotImplementedError("TODO: fold the finished group into its prefix")
        else:
            cur.append(ch)
    return "".join(cur)
