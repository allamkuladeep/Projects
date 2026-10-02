from typing import List, Optional
from core.structures import ListNode, TreeNode
def strongly_connected_components(n: int, edges: List[List[int]]) -> List[List[int]]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
    return _tarjan(n, adj)


def _tarjan(n: int, adj: List[List[int]]) -> List[List[int]]:
    index, low = [-1] * n, [0] * n
    on_stack = [False] * n
    stack, comps = [], []
    t = 0

    def dfs(u: int) -> None:
        nonlocal t
        index[u] = low[u] = t
        t += 1
        stack.append(u)
        on_stack[u] = True
        for v in adj[u]:
            if index[v] == -1:
                dfs(v)
                low[u] = min(low[u], low[v])
            elif on_stack[v]:
                low[u] = min(low[u], index[v])
        if low[u] == index[u]:
            comp = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                comp.append(w)
                if w == u:
                    break
            comps.append(comp)

    for u in range(n):
        if index[u] == -1:
            dfs(u)
    return comps
