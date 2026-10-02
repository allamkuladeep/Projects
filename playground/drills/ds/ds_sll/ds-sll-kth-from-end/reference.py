from typing import List, Optional
from core.structures import ListNode, TreeNode


def kth_from_end(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    lead = head
    for _ in range(k):
        lead = lead.next
    trail = head
    while lead is not None:
        lead = lead.next
        trail = trail.next
    return trail
