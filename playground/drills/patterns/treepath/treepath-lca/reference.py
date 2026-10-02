from typing import List, Optional
from core.structures import ListNode, TreeNode
def lowest_common_ancestor(root: TreeNode, p: int, q: int) -> int:
    def go(node: Optional[TreeNode]) -> Optional[TreeNode]:
        if node is None or node.val == p or node.val == q:
            return node
        left = go(node.left)
        right = go(node.right)
        if left is not None and right is not None:
            return node
        return left if left is not None else right

    return go(root).val
