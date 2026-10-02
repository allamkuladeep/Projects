from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_camera_cover(root: Optional[TreeNode]) -> int:
    INF = float("inf")

    def dfs(node):
        """-> (camera here, covered by a child, waiting for the parent)"""
        if node is None:
            return INF, 0, INF            # an empty child is "covered" and can host no camera
        kids = [dfs(node.left), dfs(node.right)]
        cam = 1 + sum(min(k) for k in kids)
        waiting = sum(k[1] for k in kids)
        # TODO: covered = sum(min(k[0], k[1])) + cheapest extra cost to force at least one child camera
        raise NotImplementedError("TODO: compute the covered-by-a-child state")
        return cam, covered, waiting

    cam, covered, _ = dfs(root)
    return int(min(cam, covered))
