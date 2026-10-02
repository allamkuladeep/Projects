from typing import List, Optional
from core.structures import ListNode, TreeNode


def remove_kth_from_end(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    lead = trail = dummy
    for _ in range(k + 1):
        lead = lead.next
    while lead is not None:
        lead = lead.next
        trail = trail.next
    trail.next = trail.next.next
    return dummy.next
