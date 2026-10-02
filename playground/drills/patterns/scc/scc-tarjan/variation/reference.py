from typing import List, Optional
from core.structures import ListNode, TreeNode
def count_scc(n: int, edges: List[List[int]]) -> int:
    adj = [[] for _ in range(n)]
    radj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        radj[v].append(u)
    seen = [False] * n
    order = []
    for s in range(n):
        if seen[s]:
            continue
        seen[s] = True
        st = [(s, 0)]
        while st:
            u, i = st[-1]
            if i < len(adj[u]):
                st[-1] = (u, i + 1)
                v = adj[u][i]
                if not seen[v]:
                    seen[v] = True
                    st.append((v, 0))
            else:
                st.pop()
                order.append(u)
    comp = [-1] * n
    count = 0
    for s in reversed(order):
        if comp[s] != -1:
            continue
        comp[s] = count
        st = [s]
        while st:
            u = st.pop()
            for v in radj[u]:
                if comp[v] == -1:
                    comp[v] = count
                    st.append(v)
        count += 1
    return count
