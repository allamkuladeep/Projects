from typing import List, Optional
from core.structures import ListNode, TreeNode
def count_distinct_windows(nums: List[int], k: int) -> List[int]:
    freq = {}
    res = []
    for r, x in enumerate(nums):
        freq[x] = freq.get(x, 0) + 1        # x enters
        if r >= k:
            out = nums[r - k]               # nums[r - k] leaves
            freq[out] -= 1
            # TODO: when freq[out] reaches 0, delete the key so len(freq) counts only window values
        if r >= k - 1:
            res.append(len(freq))
    return res
