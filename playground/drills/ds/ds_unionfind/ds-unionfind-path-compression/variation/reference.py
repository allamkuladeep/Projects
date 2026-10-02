from typing import List, Optional
from core.structures import ListNode, TreeNode


def halve_paths(parent: List[int], queries: List[int]) -> List[int]:
    for x in queries:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
    return parent
