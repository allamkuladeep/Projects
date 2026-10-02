from typing import List, Optional
from core.structures import ListNode, TreeNode
def union_area(a: List[int], b: List[int]) -> int:
    area_a = (a[2] - a[0]) * (a[3] - a[1])
    area_b = (b[2] - b[0]) * (b[3] - b[1])
    # TODO: overlap width = min(right edges) - max(left edges) clamped at 0; height likewise
    w = 0
    h = 0
    return area_a + area_b - w * h
