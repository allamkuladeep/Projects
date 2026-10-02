from typing import List, Optional
from core.structures import ListNode, TreeNode
def num_islands2(m: int, n: int, positions: List[List[int]]) -> List[int]:
    parent = [-1] * (m * n)             # -1 = water
    count = 0
    out = []

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for r, c in positions:
        cell = r * n + c
        if parent[cell] == -1:
            parent[cell] = cell
            count += 1
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and parent[nr * n + nc] != -1:
                    # TODO: union cell with the neighbour; a merge of two roots reduces count
                    raise NotImplementedError("TODO: union and decrement count on a real merge")
        out.append(count)
    return out
