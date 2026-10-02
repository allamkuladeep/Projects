from typing import List, Optional
from core.structures import ListNode, TreeNode


def create_sorted_array(instructions: List[int]) -> int:
    m = max(instructions)
    tree = [0] * (m + 1)                # Fenwick tree: count of each inserted value

    def add(i):
        while i <= m:
            tree[i] += 1
            i += i & -i

    def prefix(i):                      # how many inserted values are <= i
        s = 0
        while i > 0:
            s += tree[i]
            i -= i & -i
        return s

    cost = 0
    for inserted, x in enumerate(instructions):
        # TODO: add min(#inserted values < x, #inserted values > x) to cost, then insert x
        raise NotImplementedError("TODO: two prefix queries and one update")
    return cost
