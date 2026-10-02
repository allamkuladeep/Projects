from typing import List, Optional
from core.structures import ListNode, TreeNode
def lca_queries(parent: List[int], queries: List[List[int]]) -> List[int]:
    n = len(parent)
    children = [[] for _ in range(n)]
    root = 0
    for v, p in enumerate(parent):
        if p == -1:
            root = v
        else:
            children[p].append(v)
    depth = [0] * n
    order = [root]
    for v in order:                      # BFS order gives depths
        for c in children[v]:
            depth[c] = depth[v] + 1
            order.append(c)
    LOG = max(1, n.bit_length())
    up = [[p if p != -1 else v for v, p in enumerate(parent)]]
    for j in range(1, LOG):
        prev = up[j - 1]
        up.append([prev[prev[v]] for v in range(n)])

    def lca(u: int, v: int) -> int:
        if depth[u] < depth[v]:
            u, v = v, u
        diff, j = depth[u] - depth[v], 0
        while diff:
            if diff & 1:
                # TODO: jump u up by 2^j
                raise NotImplementedError("TODO: u = up[j][u]")
            diff >>= 1
            j += 1
        if u == v:
            return u
        for j in range(LOG - 1, -1, -1):
            # TODO: jump both nodes while their 2^j-th ancestors differ
            raise NotImplementedError("TODO: if up[j][u] != up[j][v], move both up")
        return up[0][u]

    return [lca(u, v) for u, v in queries]
