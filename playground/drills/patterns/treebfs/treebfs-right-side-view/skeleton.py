from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def right_side_view(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    view = []
    q = deque([root])
    while q:
        size = len(q)
        for i in range(size):
            node = q.popleft()
            # TODO: if this is the last node of the level (i == size - 1), record its value
            # TODO: enqueue the children for the next level
            raise NotImplementedError("TODO: record the last node of each level and enqueue children")
    return view
