from typing import List, Optional
from core.structures import ListNode, TreeNode


def partition(head: Optional[ListNode], x: int) -> Optional[ListNode]:
    less = less_tail = ListNode(0)
    more = more_tail = ListNode(0)
    cur = head
    while cur:
        if cur.val < x:
            less_tail.next = cur
            less_tail = cur
        else:
            more_tail.next = cur
            more_tail = cur
        cur = cur.next
    more_tail.next = None
    less_tail.next = more.next
    return less.next
