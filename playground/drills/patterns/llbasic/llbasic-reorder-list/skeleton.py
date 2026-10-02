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
        # TODO: weave -- first -> second -> (old first.next), then advance both pointers
        raise NotImplementedError("TODO: link one node from each half")
