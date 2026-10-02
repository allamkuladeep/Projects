from typing import List, Optional
from core.structures import ListNode, TreeNode
def radix_sort(nums: List[int]) -> List[int]:
    if not nums:
        return []
    out = list(nums)
    m = max(out)
    exp = 1
    while m // exp > 0:
        buckets = [[] for _ in range(10)]
        for x in out:
            # TODO: append x to the bucket of its current digit (x // exp) % 10
            pass
        out = [x for b in buckets for x in b]
        exp *= 10
    return out
