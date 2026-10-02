from typing import List, Optional
from core.structures import ListNode, TreeNode
def path_sum(root: Optional[TreeNode], target: int) -> List[List[int]]:
    out = []
    path = []

    def dfs(node: Optional[TreeNode], remaining: int) -> None:
        if node is None:
            return
        path.append(node.val)
        remaining -= node.val
        if node.left is None and node.right is None:
            if remaining == 0:
                out.append(path[:])
        else:
            dfs(node.left, remaining)
            dfs(node.right, remaining)
        path.pop()

    dfs(root, target)
    return out
