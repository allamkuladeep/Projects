from typing import List, Optional
from core.structures import ListNode, TreeNode


from collections import Counter


def subset_sums(items):
    """All 2^len(items) subset sums (with repeats), built by doubling."""
    sums = [0]
    for x in items:
        sums += [s + x for s in sums]
    return sums


def count_subsets_with_sum(nums: List[int], target: int) -> int:
    half = len(nums) // 2
    right = Counter(subset_sums(nums[half:]))
    return sum(right.get(target - a, 0) for a in subset_sums(nums[:half]))
