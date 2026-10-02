from typing import List, Optional
from core.structures import ListNode, TreeNode


def compress_paths(parent: List[int], queries: List[int]) -> List[int]:
    def find(x: int) -> int:
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root and x != root:      # second pass: relink the whole path
            nxt = parent[x]
            parent[x] = root
            x = nxt
        return root

    for q in queries:
        find(q)
    return parent
