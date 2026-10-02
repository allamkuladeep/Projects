from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from core.structures import ListNode
class Solution:
    def removeNthFromEnd(self, head, n):
        d = ListNode(0, head); fast = slow = d
        for _ in range(n+1): fast = fast.next
        while fast: fast, slow = fast.next, slow.next
        slow.next = slow.next.next
        return d.next
