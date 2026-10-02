from typing import List, Optional
from core.structures import ListNode, TreeNode


def kth_smallest(root: Optional[TreeNode], k: int) -> int:
    stack, node = [], root
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right
    return -1
