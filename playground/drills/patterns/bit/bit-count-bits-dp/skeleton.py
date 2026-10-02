from typing import List, Optional
from core.structures import ListNode, TreeNode
def count_bits(n: int) -> List[int]:
    ans = [0] * (n + 1)
    for i in range(1, n + 1):
        # TODO: i & (i - 1) drops the lowest set bit; reuse its answer and add one
        ans[i] = 0
    return ans
