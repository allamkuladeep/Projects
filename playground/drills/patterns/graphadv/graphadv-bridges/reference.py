from typing import List, Optional
from core.structures import ListNode, TreeNode
def critical_connections(n: int, connections: List[List[int]]) -> List[List[int]]:
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(connections):
        adj[u].append((v, i))
        adj[v].append((u, i))
    disc = [-1] * n
    low = [0] * n
    timer = 0
    bridges = []

    def dfs(u: int, parent_edge: int) -> None:
        nonlocal timer
        disc[u] = low[u] = timer
        timer += 1
        for v, i in adj[u]:
            if i == parent_edge:
                continue
            if disc[v] == -1:
                dfs(v, i)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u]:
                    bridges.append([u, v])
            else:
                low[u] = min(low[u], disc[v])

    for s in range(n):
        if disc[s] == -1:
            dfs(s, -1)
    return bridges
