from typing import List, Optional
from core.structures import ListNode, TreeNode
def sorted_array_to_bst(nums: List[int]) -> Optional[TreeNode]:
    def build(lo: int, hi: int) -> Optional[TreeNode]:
        if lo > hi:
            return None
        # TODO: make nums[mid] the root and build both halves
        raise NotImplementedError("TODO: mid = (lo + hi) // 2; root.left = build(lo, mid - 1); ...")

    return build(0, len(nums) - 1)
