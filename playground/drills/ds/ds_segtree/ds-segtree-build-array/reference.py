from typing import List, Optional
from core.structures import ListNode, TreeNode


def build_segment_tree(nums: List[int]) -> List[int]:
    n = len(nums)
    tree = [0] * (4 * n)

    def build(node: int, lo: int, hi: int) -> None:
        if lo == hi:
            tree[node] = nums[lo]
            return
        mid = (lo + hi) // 2
        build(2 * node, lo, mid)
        build(2 * node + 1, mid + 1, hi)
        tree[node] = tree[2 * node] + tree[2 * node + 1]

    if n:
        build(1, 0, n - 1)
    return tree
