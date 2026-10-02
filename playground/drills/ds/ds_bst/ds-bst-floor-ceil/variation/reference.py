from typing import List, Optional
from core.structures import ListNode, TreeNode


def pred_succ(root: Optional[TreeNode], queries: List[int]) -> List[List[Optional[int]]]:
    out = []
    for q in queries:
        pred = succ = None
        node = root
        while node is not None:         # largest key < q
            if node.val < q:
                pred = node.val
                node = node.right
            else:
                node = node.left
        node = root
        while node is not None:         # smallest key > q
            if node.val > q:
                succ = node.val
                node = node.left
            else:
                node = node.right
        out.append([pred, succ])
    return out
