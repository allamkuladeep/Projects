from typing import List, Optional
from core.structures import ListNode, TreeNode


def build_segment_tree(nums: List[int]) -> List[int]:
    n = len(nums)
    tree = [0] * (4 * n)

    def build(node: int, lo: int, hi: int) -> None:
        if lo == hi:
            # TODO: a leaf stores nums[lo]
            raise NotImplementedError("TODO: fill the leaf")
        mid = (lo + hi) // 2
        # TODO: build children 2*node over [lo, mid] and 2*node+1 over [mid+1, hi], then sum them
        raise NotImplementedError("TODO: build both halves and combine")

    if n:
        build(1, 0, n - 1)
    return tree
