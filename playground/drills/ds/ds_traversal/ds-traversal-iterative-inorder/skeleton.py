from typing import List, Optional
from core.structures import ListNode, TreeNode


def inorder_iterative(root: Optional[TreeNode]) -> List[int]:
    out, stack, node = [], [], root
    while node is not None or stack:
        while node is not None:
            # TODO: push node onto the stack and move to its left child
            raise NotImplementedError("TODO: walk down the left spine")
        node = stack.pop()              # leftmost unvisited node
        out.append(node.val)
        node = node.right               # then its right subtree
    return out
