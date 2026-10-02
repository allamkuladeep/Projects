from typing import List, Optional
from core.structures import ListNode, TreeNode


def partition(head: Optional[ListNode], x: int) -> Optional[ListNode]:
    less = less_tail = ListNode(0)
    more = more_tail = ListNode(0)
    cur = head
    while cur:
        # TODO: append cur to the 'less' chain or the 'more' chain
        raise NotImplementedError("TODO: route the node to one of the chains")
    more_tail.next = None
    less_tail.next = more.next
    return less.next
