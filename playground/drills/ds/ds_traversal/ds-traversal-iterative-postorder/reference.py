from typing import List, Optional
from core.structures import ListNode, TreeNode


def postorder_iterative(root: Optional[TreeNode]) -> List[int]:
    out, stack = [], []
    node, last = root, None
    while node is not None or stack:
        if node is not None:
            stack.append(node)
            node = node.left
        else:
            peek = stack[-1]
            if peek.right is not None and last is not peek.right:
                node = peek.right
            else:
                out.append(peek.val)
                last = stack.pop()
    return out
