from typing import List, Optional
from core.structures import ListNode, TreeNode


def circular_array_loop(nums: List[int]) -> bool:
    a = list(nums)
    n = len(a)

    def nxt(i):
        return (i + a[i]) % n

    for i in range(n):
        if a[i] == 0:
            continue
        sign = a[i]
        slow, fast = i, nxt(i)
        while a[fast] * sign > 0 and a[nxt(fast)] * sign > 0:
            if slow == fast:
                # TODO: a meeting means a same-direction cycle -- reject it only if it is a self-loop
                raise NotImplementedError("TODO: decide whether the cycle counts")
            slow, fast = nxt(slow), nxt(nxt(fast))
        j = i                       # no loop from i: mark its same-direction path dead
        while a[j] * sign > 0:
            k = nxt(j)
            a[j] = 0
            j = k
    return False
