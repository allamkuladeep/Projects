from typing import List, Optional
from core.structures import ListNode, TreeNode


def can_complete_circuit(gas: List[int], cost: List[int]) -> int:
    if sum(gas) < sum(cost):
        return -1
    start, tank = 0, 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            # TODO: no station in start..i works -- restart just after i with an empty tank
            raise NotImplementedError("TODO: reset start and tank")
    return start
