from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def lowestCommonAncestor(self, root, p, q):
        def dfs(n):
            if not n: return None
            if n.val == p or n.val == q: return n
            l, r = dfs(n.left), dfs(n.right)
            return n if l and r else l or r
        return dfs(root).val
