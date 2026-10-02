from typing import List, Optional
from core.structures import ListNode, TreeNode
from functools import cmp_to_key
def _cmp(a: str, b: str) -> int:
    if a + b > b + a:
        return -1
    if a + b < b + a:
        return 1
    return 0
def largest_number(nums: List[int]) -> str:
    strs = sorted(map(str, nums), key=cmp_to_key(_cmp))
    if strs[0] == "0":
        return "0"
    return "".join(strs)
