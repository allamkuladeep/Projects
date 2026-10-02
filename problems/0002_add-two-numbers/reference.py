from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from core.structures import ListNode
class Solution:
    def addTwoNumbers(self, l1, l2):
        d = t = ListNode(); carry = 0
        while l1 or l2 or carry:
            s = carry + (l1.val if l1 else 0) + (l2.val if l2 else 0)
            carry, v = divmod(s, 10)
            t.next = ListNode(v); t = t.next
            l1 = l1.next if l1 else None; l2 = l2.next if l2 else None
        return d.next
