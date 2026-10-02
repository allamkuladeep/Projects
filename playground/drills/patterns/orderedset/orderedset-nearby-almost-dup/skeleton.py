from typing import List, Optional
from core.structures import ListNode, TreeNode

import bisect


def contains_nearby_almost_duplicate(nums: List[int], index_diff: int, value_diff: int) -> bool:
    window = []                                  # sorted values of the last index_diff elements
    for i, x in enumerate(nums):
        # TODO: find the smallest window value >= x - value_diff and test it against x + value_diff
        raise NotImplementedError("TODO: query the sorted window")
        bisect.insort(window, x)
        if len(window) > index_diff:
            window.pop(bisect.bisect_left(window, nums[i - index_diff]))
    return False
