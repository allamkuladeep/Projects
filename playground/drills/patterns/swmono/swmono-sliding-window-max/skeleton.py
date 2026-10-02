from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque
def max_sliding_window(nums: List[int], k: int) -> List[int]:
    dq = deque()            # indices, values decreasing from front to back
    out = []
    for i, x in enumerate(nums):
        # TODO: pop from the back while nums[dq[-1]] <= x (those can never be a max again)
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()    # the front left the window
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out
