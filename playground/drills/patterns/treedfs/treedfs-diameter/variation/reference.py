from typing import List, Optional
from core.structures import ListNode, TreeNode
def longest_univalue_path(root: Optional[TreeNode]) -> int:
    best = 0

    def arm(node: Optional[TreeNode]) -> int:
        nonlocal best
        if node is None:
            return 0
        l = arm(node.left)
        r = arm(node.right)
        al = l + 1 if node.left is not None and node.left.val == node.val else 0
        ar = r + 1 if node.right is not None and node.right.val == node.val else 0
        best = max(best, al + ar)
        return max(al, ar)

    arm(root)
    return best
