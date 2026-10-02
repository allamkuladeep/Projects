from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from collections import deque
class Solution:
    def alienOrder(self, words):
        adj = {c: set() for w in words for c in w}; indeg = {c: 0 for c in adj}
        for a, b in zip(words, words[1:]):
            for x, y in zip(a, b):
                if x != y:
                    if y not in adj[x]: adj[x].add(y); indeg[y] += 1
                    break
            else:
                if len(a) > len(b): return ""
        q = deque(c for c in indeg if indeg[c] == 0); out = []
        while q:
            c = q.popleft(); out.append(c)
            for d in adj[c]:
                indeg[d] -= 1
                if indeg[d] == 0: q.append(d)
        return ''.join(out) if len(out) == len(adj) else ""
