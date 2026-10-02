from typing import List, Optional
from core.structures import ListNode, TreeNode

import bisect


def contains_nearby_almost_duplicate(nums: List[int], index_diff: int, value_diff: int) -> bool:
    window = []                                  # sorted values of the last index_diff elements
    for i, x in enumerate(nums):
        j = bisect.bisect_left(window, x - value_diff)
        if j < len(window) and window[j] <= x + value_diff:
            return True
        bisect.insort(window, x)
        if len(window) > index_diff:
            window.pop(bisect.bisect_left(window, nums[i - index_diff]))
    return False
