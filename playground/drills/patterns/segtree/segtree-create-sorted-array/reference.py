from typing import List, Optional
from core.structures import ListNode, TreeNode


def create_sorted_array(instructions: List[int]) -> int:
    m = max(instructions)
    tree = [0] * (m + 1)

    def add(i):
        while i <= m:
            tree[i] += 1
            i += i & -i

    def prefix(i):
        s = 0
        while i > 0:
            s += tree[i]
            i -= i & -i
        return s

    cost = 0
    for inserted, x in enumerate(instructions):
        less = prefix(x - 1)
        greater = inserted - prefix(x)
        cost += min(less, greater)
        add(x)
    return cost
