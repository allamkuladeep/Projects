from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from core.structures import ListNode
class Solution:
    def mergeTwoLists(self, list1, list2):
        d = t = ListNode()
        while list1 and list2:
            if list1.val <= list2.val: t.next, list1 = list1, list1.next
            else: t.next, list2 = list2, list2.next
            t = t.next
        t.next = list1 or list2
        return d.next
