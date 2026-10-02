from typing import List, Optional
from core.structures import ListNode, TreeNode
def diameter(root: Optional[TreeNode]) -> int:
    best = 0

    def depth(node: Optional[TreeNode]) -> int:
        nonlocal best
        if node is None:
            return 0
        l = depth(node.left)
        r = depth(node.right)
        # TODO: the longest path through `node` has l + r edges -- update best
        # TODO: return the height of this subtree
        raise NotImplementedError("TODO: update best with l + r and return 1 + max(l, r)")

    depth(root)
    return best
