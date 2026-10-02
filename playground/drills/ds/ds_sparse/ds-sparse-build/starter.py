from typing import List, Optional
from core.structures import ListNode, TreeNode


def build_sparse_table(nums: List[int]) -> List[List[int]]:
    """Rows 0..floor(log2 n); table[k][i] = min of nums[i : i + 2**k]."""
    pass
