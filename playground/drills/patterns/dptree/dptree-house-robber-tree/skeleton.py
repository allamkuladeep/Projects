from typing import List, Optional
from core.structures import ListNode, TreeNode


def rob_tree(root: Optional[TreeNode]) -> int:
    def dfs(node):
        """-> (best with node robbed, best with node skipped)"""
        if node is None:
            return 0, 0
        lt, ls = dfs(node.left)
        rt, rs = dfs(node.right)
        # TODO: take = node.val + ls + rs; skip = max(lt, ls) + max(rt, rs)
        raise NotImplementedError("TODO: combine the children's (take, skip) pairs")
    return max(dfs(root))
