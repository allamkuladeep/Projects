from typing import List, Optional
from core.structures import ListNode, TreeNode
def max_path_sum(root: TreeNode) -> int:
    best = float("-inf")

    def gain(node: Optional[TreeNode]) -> int:
        nonlocal best
        if node is None:
            return 0
        l = max(0, gain(node.left))
        r = max(0, gain(node.right))
        best = max(best, node.val + l + r)
        return node.val + max(l, r)

    gain(root)
    return best
