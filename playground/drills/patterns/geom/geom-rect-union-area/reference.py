from typing import List, Optional
from core.structures import ListNode, TreeNode
def union_area(a: List[int], b: List[int]) -> int:
    area_a = (a[2] - a[0]) * (a[3] - a[1])
    area_b = (b[2] - b[0]) * (b[3] - b[1])
    w = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    h = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    return area_a + area_b - w * h
