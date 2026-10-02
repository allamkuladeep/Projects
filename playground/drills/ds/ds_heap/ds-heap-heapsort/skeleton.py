from typing import List, Optional
from core.structures import ListNode, TreeNode


def _sift_down(a: List[int], i: int, n: int) -> None:
    """Max-heap sift down inside a[:n]."""
    while True:
        largest = i
        left, right = 2 * i + 1, 2 * i + 2
        if left < n and a[left] > a[largest]:
            largest = left
        if right < n and a[right] > a[largest]:
            largest = right
        if largest == i:
            return
        a[i], a[largest] = a[largest], a[i]
        i = largest


def heap_sort(nums: List[int]) -> None:
    n = len(nums)
    for i in range(n // 2 - 1, -1, -1):     # phase 1: build a max-heap
        _sift_down(nums, i, n)
    for end in range(n - 1, 0, -1):         # phase 2: nums[end:] is sorted
        # TODO: swap the max (nums[0]) into position end, then sift the new root down inside nums[:end]
        pass
