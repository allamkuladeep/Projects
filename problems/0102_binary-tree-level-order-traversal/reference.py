from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from collections import deque
class Solution:
    def levelOrder(self, root):
        if not root: return []
        out, q = [], deque([root])
        while q:
            lvl = []
            for _ in range(len(q)):
                n = q.popleft(); lvl.append(n.val)
                if n.left: q.append(n.left)
                if n.right: q.append(n.right)
            out.append(lvl)
        return out
