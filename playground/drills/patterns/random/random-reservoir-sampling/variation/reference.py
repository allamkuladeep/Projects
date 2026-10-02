from typing import List, Optional
from core.structures import ListNode, TreeNode
import random
def pick_index(nums: List[int], target: int, rng: random.Random) -> int:
    ans, c = -1, 0
    for i, x in enumerate(nums):
        if x == target:
            c += 1
            if rng.randint(1, c) == 1:
                ans = i
    return ans
