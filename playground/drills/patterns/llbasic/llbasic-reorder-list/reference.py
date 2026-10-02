from typing import List, Optional
from core.structures import ListNode, TreeNode


def reorder_list(head: Optional[ListNode]) -> None:
    if head is None or head.next is None:
        return
    slow, fast = head, head.next
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    second = slow.next
    slow.next = None                    # cut after the middle
    prev = None
    while second:                       # reverse the second half
        nxt = second.next
        second.next = prev
        prev, second = second, nxt
    first, second = head, prev
    while second:
        n1, n2 = first.next, second.next
        first.next = second
        second.next = n1
        first, second = n1, n2
