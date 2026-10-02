from typing import List, Optional
from core.structures import ListNode, TreeNode
def euler_path(n: int, edges: List[List[int]]) -> List[int]:
    m = len(edges)
    adj = [[] for _ in range(n)]
    out_deg, in_deg = [0] * n, [0] * n
    for u, v in edges:
        adj[u].append(v)
        out_deg[u] += 1
        in_deg[v] += 1
    start, plus, minus = -1, 0, 0
    for v in range(n):
        d = out_deg[v] - in_deg[v]
        if d == 1:
            plus, start = plus + 1, v
        elif d == -1:
            minus += 1
        elif d != 0:
            return []
    if not (plus == minus == 0 or plus == minus == 1):
        return []
    if start == -1:
        start = next(v for v in range(n) if out_deg[v] > 0)
    stack, path = [start], []
    while stack:
        u = stack[-1]
        if adj[u]:
            stack.append(adj[u].pop())
        else:
            path.append(stack.pop())
    path.reverse()
    return path if len(path) == m + 1 else []
