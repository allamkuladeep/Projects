from typing import List, Optional
from core.structures import ListNode, TreeNode


def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    prev, cur = None, head
    while cur is not None:
        nxt = cur.next           # save the rest of the list before rewiring
        # TODO: point cur.next back at prev
        prev = cur
        cur = nxt
    return prev
