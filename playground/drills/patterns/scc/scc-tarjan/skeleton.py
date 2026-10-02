from typing import List, Optional
from core.structures import ListNode, TreeNode
def strongly_connected_components(n: int, edges: List[List[int]]) -> List[List[int]]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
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
            # TODO: u is a component root: pop the stack down to u (clearing on_stack) and record the component
            raise NotImplementedError("TODO: pop one component")

    for u in range(n):
        if index[u] == -1:
            dfs(u)
    return comps
