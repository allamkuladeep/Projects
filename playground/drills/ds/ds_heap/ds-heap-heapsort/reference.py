from typing import List, Optional
from core.structures import ListNode, TreeNode


def _sift_down(a: List[int], i: int, n: int) -> None:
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
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(nums, i, n)
    for end in range(n - 1, 0, -1):
        nums[0], nums[end] = nums[end], nums[0]
        _sift_down(nums, 0, end)
