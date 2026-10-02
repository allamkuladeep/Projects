from typing import List, Optional
from core.structures import ListNode, TreeNode


def edges_to_adj(n: int, edges: List[List[int]], directed: bool) -> List[List[int]]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        # TODO: record u -> v, and v -> u as well when the graph is undirected
        raise NotImplementedError("TODO: add the edge to the adjacency list")
    for nbrs in adj:
        nbrs.sort()
    return adj
