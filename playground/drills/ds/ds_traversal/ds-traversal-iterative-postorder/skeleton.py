from typing import List, Optional
from core.structures import ListNode, TreeNode


def postorder_iterative(root: Optional[TreeNode]) -> List[int]:
    out, stack = [], []
    node, last = root, None             # last = most recently emitted node
    while node is not None or stack:
        if node is not None:
            stack.append(node)          # walk down the left spine
            node = node.left
        else:
            peek = stack[-1]
            # TODO: if peek.right exists and is not `last`, continue into it (node = peek.right);
            #       otherwise emit peek.val and pop it into `last`
            raise NotImplementedError("TODO: decide between going right and emitting the top node")
    return out
