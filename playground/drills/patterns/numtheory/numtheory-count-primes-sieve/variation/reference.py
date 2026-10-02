from typing import List, Optional
from core.structures import ListNode, TreeNode
def factorize_all(nums: List[int]) -> List[List[int]]:
    if not nums:
        return []
    m = max(nums)
    spf = list(range(m + 1))
    i = 2
    while i * i <= m:
        if spf[i] == i:
            for j in range(i * i, m + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1
    out = []
    for x in nums:
        f = []
        while x > 1:
            p = spf[x]
            f.append(p)
            x //= p
        out.append(f)
    return out
