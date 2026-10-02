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
            # TODO: at a leaf, record a copy of the path when remaining == 0
            raise NotImplementedError("TODO: append path[:] to out when remaining is 0")
        else:
            dfs(node.left, remaining)
            dfs(node.right, remaining)
        path.pop()              # backtrack before returning to the parent

    dfs(root, target)
    return out
