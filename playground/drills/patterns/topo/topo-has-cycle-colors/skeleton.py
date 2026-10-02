from typing import List, Optional
from core.structures import ListNode, TreeNode
WHITE, GRAY, BLACK = 0, 1, 2


def has_cycle(n: int, edges: List[List[int]]) -> bool:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
    color = [WHITE] * n

    def dfs(u: int) -> bool:
        color[u] = GRAY
        for v in adj[u]:
            # TODO: GRAY neighbour -> cycle; WHITE neighbour -> recurse (and propagate True)
            raise NotImplementedError("TODO: classify the edge u -> v by color[v]")
        color[u] = BLACK
        return False

    return any(color[u] == WHITE and dfs(u) for u in range(n))
