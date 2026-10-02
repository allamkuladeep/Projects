from typing import List, Optional
from core.structures import ListNode, TreeNode
def count_distinct_windows(nums: List[int], k: int) -> List[int]:
    freq = {}
    res = []
    for r, x in enumerate(nums):
        freq[x] = freq.get(x, 0) + 1
        if r >= k:
            out = nums[r - k]
            freq[out] -= 1
            if freq[out] == 0:
                del freq[out]
        if r >= k - 1:
            res.append(len(freq))
    return res
