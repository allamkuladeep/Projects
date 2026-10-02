from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def reverseWords(self, s):
        return " ".join(reversed(s.split()))
