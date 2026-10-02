from typing import List, Optional
from core.structures import ListNode, TreeNode


def adj_to_edges(adj: List[List[int]]) -> List[List[int]]:
    edges = [[u, v] for u, nbrs in enumerate(adj) for v in nbrs if u < v]
    edges.sort()
    return edges
