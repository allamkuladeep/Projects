from typing import List, Optional
from core.structures import ListNode, TreeNode


MOD = 10**9 + 7


def sum_subarray_mins(arr: List[int]) -> int:
    n = len(arr)
    left = [0] * n      # i - (index of previous strictly smaller), or i + 1
    right = [0] * n     # (index of next smaller-or-equal) - i, or n - i
    stack = []
    for i in range(n):
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()
        left[i] = i - stack[-1] if stack else i + 1
        stack.append(i)
    stack = []
    for i in range(n - 1, -1, -1):
        while stack and arr[stack[-1]] > arr[i]:
            stack.pop()
        right[i] = stack[-1] - i if stack else n - i
        stack.append(i)
    total = 0
    for i in range(n):
        # TODO: arr[i] is the minimum of left[i] * right[i] subarrays -- add its contribution
        raise NotImplementedError("TODO: add the contribution of arr[i]")
    return total % MOD
