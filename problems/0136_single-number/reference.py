from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from functools import reduce
from operator import xor
class Solution:
    def singleNumber(self, nums): return reduce(xor, nums)
