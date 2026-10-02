from typing import List, Optional
from core.structures import ListNode, TreeNode


def inorder_iterative(root: Optional[TreeNode]) -> List[int]:
    out, stack, node = [], [], root
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.val)
        node = node.right
    return out
