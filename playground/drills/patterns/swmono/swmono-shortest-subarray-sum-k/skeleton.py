from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque
def shortest_subarray(nums: List[int], k: int) -> int:
    P = [0]
    for x in nums:
        P.append(P[-1] + x)
    best = len(nums) + 1
    dq = deque()            # indices into P, P increasing from front to back
    for j in range(len(P)):
        while dq and P[j] - P[dq[0]] >= k:
            # TODO: j - dq[0] is a candidate length; record it and pop the front
            raise NotImplementedError("TODO: record the candidate and pop the front")
        while dq and P[dq[-1]] >= P[j]:
            dq.pop()
        dq.append(j)
    return best if best <= len(nums) else -1
