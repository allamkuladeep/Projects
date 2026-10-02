from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from collections import deque, defaultdict
class Solution:
    def verticalOrder(self, root):
        if not root: return []
        cols = defaultdict(list); q = deque([(root, 0)]); lo = hi = 0
        while q:
            n, c = q.popleft(); cols[c].append(n.val); lo = min(lo, c); hi = max(hi, c)
            if n.left: q.append((n.left, c-1))
            if n.right: q.append((n.right, c+1))
        return [cols[c] for c in range(lo, hi+1)]
