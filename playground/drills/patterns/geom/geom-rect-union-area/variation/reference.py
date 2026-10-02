from typing import List, Optional
from core.structures import ListNode, TreeNode
def intersection(a: List[int], b: List[int]) -> List[int]:
    x1, y1 = max(a[0], b[0]), max(a[1], b[1])
    x2, y2 = min(a[2], b[2]), min(a[3], b[3])
    if x1 < x2 and y1 < y2:
        return [x1, y1, x2, y2]
    return []
