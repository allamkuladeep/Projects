from typing import List, Optional
from core.structures import ListNode, TreeNode


def floor_ceil(root: Optional[TreeNode], queries: List[int]) -> List[List[Optional[int]]]:
    out = []
    for q in queries:
        fl = ce = None
        node = root
        while node is not None:
            if node.val == q:
                fl = ce = q
                break
            if node.val < q:
                fl = node.val
                node = node.right
            else:
                ce = node.val
                node = node.left
        out.append([fl, ce])
    return out
