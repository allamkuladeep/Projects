from typing import List, Optional
from core.structures import ListNode, TreeNode
def find_redundant_connection(edges: List[List[int]]) -> List[int]:
    n = len(edges)
    parent = list(range(n + 1))
    size = [1] * (n + 1)

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]       # path halving
            x = parent[x]
        return x

    for u, v in edges:
        ru, rv = find(u), find(v)
        # TODO: same root -> this edge is redundant; otherwise union by size
        raise NotImplementedError("TODO: return [u, v] if ru == rv, else attach the smaller tree")
    return []
