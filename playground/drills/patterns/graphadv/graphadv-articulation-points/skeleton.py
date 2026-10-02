from typing import List, Optional
from core.structures import ListNode, TreeNode
def articulation_points(n: int, edges: List[List[int]]) -> List[int]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    disc = [-1] * n
    low = [0] * n
    cut = [False] * n
    timer = 0

    def dfs(u: int, parent: int) -> None:
        nonlocal timer
        disc[u] = low[u] = timer
        timer += 1
        children = 0
        for v in adj[u]:
            if disc[v] == -1:
                children += 1
                dfs(v, u)
                # TODO: pull low[v] into low[u]; a non-root u is a cut vertex if low[v] >= disc[u]
                raise NotImplementedError("TODO: low-link update and cut-vertex test")
            elif v != parent:
                low[u] = min(low[u], disc[v])
        if parent == -1 and children > 1:
            cut[u] = True

    for s in range(n):
        if disc[s] == -1:
            dfs(s, -1)
    return [u for u in range(n) if cut[u]]
