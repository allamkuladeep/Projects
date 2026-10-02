from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def reverseList(self, head):
        prev = None
        while head:
            head.next, prev, head = prev, head, head.next
        return prev
