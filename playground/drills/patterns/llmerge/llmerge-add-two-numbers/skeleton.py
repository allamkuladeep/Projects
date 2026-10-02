from typing import List, Optional
from core.structures import ListNode, TreeNode


def add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    tail = dummy = ListNode(0)
    carry = 0
    while l1 or l2 or carry:
        total = carry
        if l1:
            total += l1.val
            l1 = l1.next
        if l2:
            total += l2.val
            l2 = l2.next
        # TODO: append the digit total % 10 and keep total // 10 as the carry
        raise NotImplementedError("TODO: emit one digit and update the carry")
    return dummy.next
