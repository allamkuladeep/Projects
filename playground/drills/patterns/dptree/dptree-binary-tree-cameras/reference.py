from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_camera_cover(root: Optional[TreeNode]) -> int:
    INF = float("inf")
    order, stack = [], [root]
    while stack:
        node = stack.pop()
        order.append(node)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    st = {None: (INF, 0, INF)}
    for node in reversed(order):
        a0, a1, a2 = st[node.left]
        b0, b1, b2 = st[node.right]
        ma = a0 if a0 < a1 else a1
        mb = b0 if b0 < b1 else b1
        cam = 1 + min(ma, a2) + min(mb, b2)
        waiting = a1 + b1
        covered = ma + mb + min(a0 - ma, b0 - mb)   # force at least one child camera
        st[node] = (cam, covered, waiting)
    cam, covered, _ = st[root]
    return int(min(cam, covered))
