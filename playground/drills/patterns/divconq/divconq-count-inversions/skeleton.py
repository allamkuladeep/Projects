from typing import List, Optional
from core.structures import ListNode, TreeNode


def count_inversions(nums: List[int]) -> int:
    def sort_count(arr):
        """Return (sorted copy of arr, inversions inside arr)."""
        if len(arr) <= 1:
            return arr[:], 0
        mid = len(arr) // 2
        left, inv_left = sort_count(arr[:mid])
        right, inv_right = sort_count(arr[mid:])
        merged, inv = [], inv_left + inv_right
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
                # TODO: the right value just placed is smaller than every remaining left value -- count them
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, inv

    return sort_count(nums)[1]
