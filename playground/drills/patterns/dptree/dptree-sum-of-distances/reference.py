from typing import List, Optional
from core.structures import ListNode, TreeNode


def sum_of_distances(n: int, edges: List[List[int]]) -> List[int]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    parent = [-1] * n
    order, seen = [0], [False] * n
    seen[0] = True
    for u in order:
        for w in adj[u]:
            if not seen[w]:
                seen[w] = True
                parent[w] = u
                order.append(w)
    size = [1] * n
    down = [0] * n
    for u in reversed(order):
        p = parent[u]
        if p >= 0:
            size[p] += size[u]
            down[p] += down[u] + size[u]
    ans = [0] * n
    ans[0] = down[0]
    for u in order[1:]:
        ans[u] = ans[parent[u]] - size[u] + (n - size[u])
    return ans
