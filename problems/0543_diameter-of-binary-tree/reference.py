from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def diameterOfBinaryTree(self, root):
        self.best = 0
        def h(n):
            if not n: return 0
            l, r = h(n.left), h(n.right)
            self.best = max(self.best, l + r)
            return 1 + max(l, r)
        h(root); return self.best
