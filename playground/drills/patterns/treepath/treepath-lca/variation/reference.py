from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def node_distance(root: TreeNode, p: int, q: int) -> int:
    parent = {root.val: None}
    depth = {root.val: 0}
    dq = deque([root])
    while dq:
        node = dq.popleft()
        for child in (node.left, node.right):
            if child is not None:
                parent[child.val] = node.val
                depth[child.val] = depth[node.val] + 1
                dq.append(child)
    a, b, steps = p, q, 0
    while depth[a] > depth[b]:
        a, steps = parent[a], steps + 1
    while depth[b] > depth[a]:
        b, steps = parent[b], steps + 1
    while a != b:
        a, b, steps = parent[a], parent[b], steps + 2
    return steps
