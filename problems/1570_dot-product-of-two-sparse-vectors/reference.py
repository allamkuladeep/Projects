from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class SparseVector:
    def __init__(self, nums):
        self.d = {i: x for i, x in enumerate(nums) if x}
    def dotProduct(self, vec):
        a, b = (self.d, vec.d) if len(self.d) < len(vec.d) else (vec.d, self.d)
        return sum(v * b[i] for i, v in a.items() if i in b)
