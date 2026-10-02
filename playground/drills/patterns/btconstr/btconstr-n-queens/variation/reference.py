from typing import List, Optional
from core.structures import ListNode, TreeNode


def total_n_queens(n: int) -> int:
    full = (1 << n) - 1

    def place(cols, diag, anti):
        if cols == full:
            return 1
        count = 0
        free = ~(cols | diag | anti) & full
        while free:
            p = free & -free                # lowest free column
            free ^= p
            count += place(cols | p, ((diag | p) << 1) & full, (anti | p) >> 1)
        return count

    return place(0, 0, 0)
