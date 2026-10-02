from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def maxPathSum(self, root):
        self.best = float('-inf')
        def gain(n):
            if not n: return 0
            l, r = max(0, gain(n.left)), max(0, gain(n.right))
            self.best = max(self.best, n.val + l + r)
            return n.val + max(l, r)
        gain(root); return self.best
