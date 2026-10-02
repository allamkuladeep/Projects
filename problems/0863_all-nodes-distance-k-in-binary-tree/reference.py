from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from collections import deque
class Solution:
    def distanceK(self, root, target, k):
        par = {}; tnode = None; st = [root]
        while st:
            n = st.pop()
            if n.val == target: tnode = n
            for c in (n.left, n.right):
                if c: par[c] = n; st.append(c)
        q = deque([tnode]); seen = {tnode}; d = 0
        while q and d < k:
            for _ in range(len(q)):
                n = q.popleft()
                for m in (n.left, n.right, par.get(n)):
                    if m and m not in seen: seen.add(m); q.append(m)
            d += 1
        return [n.val for n in q]
