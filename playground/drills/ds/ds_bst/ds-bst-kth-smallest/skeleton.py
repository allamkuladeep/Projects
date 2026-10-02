from typing import List, Optional
from core.structures import ListNode, TreeNode


def kth_smallest(root: Optional[TreeNode], k: int) -> int:
    stack, node = [], root
    while node is not None or stack:
        while node is not None:         # push the left spine
            stack.append(node)
            node = node.left
        node = stack.pop()              # next key in sorted order
        # TODO: count this visit (k -= 1) and return node.val when it is the k-th
        node = node.right
    return -1
