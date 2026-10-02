from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from collections import deque
class Solution:
    def rightSideView(self, root):
        if not root: return []
        out, q = [], deque([root])
        while q:
            for i in range(len(q)):
                n = q.popleft()
                if i == 0: out.append(n.val)
                if n.right: q.append(n.right)
                if n.left: q.append(n.left)
        return out
