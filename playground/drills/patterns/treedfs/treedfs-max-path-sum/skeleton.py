from typing import List, Optional
from core.structures import ListNode, TreeNode
def max_path_sum(root: TreeNode) -> int:
    best = float("-inf")

    def gain(node: Optional[TreeNode]) -> int:
        nonlocal best
        if node is None:
            return 0
        l = max(0, gain(node.left))     # drop a negative branch
        r = max(0, gain(node.right))
        # TODO: a path bending at `node` is worth node.val + l + r -- update best
        # TODO: return the best path that starts at node and goes down one side
        raise NotImplementedError("TODO: update best, then return node.val + max(l, r)")

    gain(root)
    return best
