from typing import List, Optional
from core.structures import ListNode, TreeNode
def spiral_order(matrix: List[List[int]]) -> List[int]:
    res = []
    if not matrix:
        return res
    top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):        # top row, left -> right
            res.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):        # right column, top -> bottom
            res.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            # TODO: walk the bottom row from right to left, then move bottom up
            raise NotImplementedError("TODO: bottom row")
        if left <= right:
            # TODO: walk the left column from bottom to top, then move left right
            raise NotImplementedError("TODO: left column")
    return res
