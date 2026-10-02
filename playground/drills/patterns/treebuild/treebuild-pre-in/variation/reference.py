from typing import List, Optional
from core.structures import ListNode, TreeNode
def build_tree_post(inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
    index = {v: i for i, v in enumerate(inorder)}
    post = len(postorder) - 1

    def build(lo: int, hi: int) -> Optional[TreeNode]:
        nonlocal post
        if lo > hi:
            return None
        root = TreeNode(postorder[post])
        post -= 1
        mid = index[root.val]
        root.right = build(mid + 1, hi)
        root.left = build(lo, mid - 1)
        return root

    return build(0, len(inorder) - 1)
