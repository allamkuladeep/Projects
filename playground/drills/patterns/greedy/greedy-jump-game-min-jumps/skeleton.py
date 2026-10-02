from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_jumps(nums: List[int]) -> int:
    n = len(nums)
    jumps = 0
    end = 0                         # last index reachable with `jumps` jumps
    far = 0                         # furthest index reachable with one more jump
    for i in range(n - 1):
        far = max(far, i + nums[i])
        if i == end:                # the current window is used up: we must jump
            if far <= i:
                return -1
            # TODO: count the jump and move end to far
            raise NotImplementedError("TODO: take the jump")
    return jumps
