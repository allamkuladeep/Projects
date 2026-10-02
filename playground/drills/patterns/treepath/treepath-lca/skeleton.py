from typing import List, Optional
from core.structures import ListNode, TreeNode
def lowest_common_ancestor(root: TreeNode, p: int, q: int) -> int:
    def go(node: Optional[TreeNode]) -> Optional[TreeNode]:
        if node is None or node.val == p or node.val == q:
            return node
        left = go(node.left)
        right = go(node.right)
        # TODO: both sides found something -> node is the LCA; otherwise pass up the side that did
        raise NotImplementedError("TODO: return node if left and right else (left or right)")

    return go(root).val
