from typing import List, Optional
from core.structures import ListNode, TreeNode
def kth_ancestors(parent: List[int], queries: List[List[int]]) -> List[int]:
    n = len(parent)
    LOG = max(1, n.bit_length())
    up = [list(parent)]
    for j in range(1, LOG):
        prev = up[j - 1]
        up.append([prev[prev[v]] if prev[v] != -1 else -1 for v in range(n)])
    out = []
    for node, k in queries:
        j = 0
        while k and node != -1:
            if k & 1:
                node = up[j][node] if j < LOG else -1
            k >>= 1
            j += 1
        out.append(node)
    return out
