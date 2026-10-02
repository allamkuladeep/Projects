from typing import List, Optional
from core.structures import ListNode, TreeNode


def _sift_down(a: List[int], i: int, n: int) -> None:
    while True:
        smallest = i
        left, right = 2 * i + 1, 2 * i + 2
        if left < n and a[left] < a[smallest]:
            smallest = left
        if right < n and a[right] < a[smallest]:
            smallest = right
        if smallest == i:
            return
        a[i], a[smallest] = a[smallest], a[i]
        i = smallest


def heapify(nums: List[int]) -> None:
    n = len(nums)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(nums, i, n)
