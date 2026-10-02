from typing import List, Optional
from core.structures import ListNode, TreeNode
def car_pooling(trips: List[List[int]], capacity: int) -> bool:
    diff = [0] * 1002
    for num, a, b in trips:
        diff[a] += num
        diff[b] -= num
    load = 0
    for d in diff:
        load += d
        if load > capacity:
            return False
    return True
