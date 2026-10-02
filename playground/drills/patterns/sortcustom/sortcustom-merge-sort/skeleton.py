from typing import List, Optional
from core.structures import ListNode, TreeNode
def _merge(a: List[int], b: List[int]) -> List[int]:
    out = []
    i = j = 0
    while i < len(a) and j < len(b):
        # TODO: append the smaller of a[i] and b[j] (a[i] on ties, for stability) and advance that pointer
        raise NotImplementedError("TODO: one merge step")
    out.extend(a[i:])
    out.extend(b[j:])
    return out
def merge_sort(nums: List[int]) -> List[int]:
    if len(nums) <= 1:
        return list(nums)
    mid = len(nums) // 2
    return _merge(merge_sort(nums[:mid]), merge_sort(nums[mid:]))
