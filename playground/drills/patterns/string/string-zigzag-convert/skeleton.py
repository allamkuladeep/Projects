from typing import List, Optional
from core.structures import ListNode, TreeNode
def convert(s: str, num_rows: int) -> str:
    if num_rows == 1 or num_rows >= len(s):
        return s
    rows = [[] for _ in range(num_rows)]
    r, step = 0, 1
    for ch in s:
        rows[r].append(ch)
        # TODO: flip step at the top row (r == 0) and the bottom row (r == num_rows - 1)
        r += step
    return "".join("".join(row) for row in rows)
