from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from core.structures import TreeNode
class Solution:
    def buildTree(self, preorder, inorder):
        idx = {v: i for i, v in enumerate(inorder)}; self.p = 0
        def build(lo, hi):
            if lo > hi: return None
            v = preorder[self.p]; self.p += 1
            n = TreeNode(v); m = idx[v]
            n.left = build(lo, m-1); n.right = build(m+1, hi)
            return n
        return build(0, len(inorder)-1)
