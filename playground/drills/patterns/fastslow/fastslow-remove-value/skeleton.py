from typing import List, Optional
from core.structures import ListNode, TreeNode
def remove_element(nums: List[int], val: int) -> None:
    w = 0                       # nums[:w] holds the kept values
    for r in range(len(nums)):
        if nums[r] != val:
            # TODO: copy nums[r] into the write slot nums[w] and advance w
            pass
    del nums[w:]
