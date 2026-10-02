from typing import List, Optional
from core.structures import ListNode, TreeNode


def is_valid_bst(root: Optional[TreeNode]) -> bool:
    stack = [(root, None, None)]        # (node, exclusive lower bound, exclusive upper bound)
    while stack:
        node, lo, hi = stack.pop()
        if node is None:
            continue
        # TODO: return False when node.val <= lo or node.val >= hi (a None bound means unbounded)
        stack.append((node.left, lo, node.val))     # left subtree must stay below node.val
        # TODO: push the right child with the bounds it must satisfy
    return True
