from typing import List, Optional
from core.structures import ListNode, TreeNode


def edges_to_adj(n: int, edges: List[List[int]], directed: bool) -> List[List[int]]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        if not directed:
            adj[v].append(u)
    for nbrs in adj:
        nbrs.sort()
    return adj
