from typing import List, Optional
from core.structures import ListNode, TreeNode
def min_edges_to_strongly_connect(n: int, edges: List[List[int]]) -> int:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
    comps = _tarjan(n, adj)
    if len(comps) == 1:
        return 0
    comp_of = [0] * n
    for cid, comp in enumerate(comps):
        for v in comp:
            comp_of[v] = cid
    has_in = [False] * len(comps)
    has_out = [False] * len(comps)
    for u, v in edges:
        # TODO: an edge between two different components gives its tail an out-edge and its head an in-edge
        raise NotImplementedError("TODO: mark has_out / has_in on cross-component edges")
    sources = has_in.count(False)
    sinks = has_out.count(False)
    return max(sources, sinks)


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
