from typing import List, Optional
from core.structures import ListNode, TreeNode
def _sort(a: List[int]):
    if len(a) <= 1:
        return list(a), 0
    mid = len(a) // 2
    left, x = _sort(a[:mid])
    right, y = _sort(a[mid:])
    out = []
    inv = x + y
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            inv += len(left) - i
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out, inv
def count_inversions(nums: List[int]) -> int:
    return _sort(nums)[1]
