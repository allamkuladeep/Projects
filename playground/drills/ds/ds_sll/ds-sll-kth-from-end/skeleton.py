from typing import List, Optional
from core.structures import ListNode, TreeNode


def kth_from_end(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    lead = head
    for _ in range(k):           # open a gap of k nodes
        lead = lead.next
    trail = head
    while lead is not None:
        # TODO: move trail forward together with lead
        lead = lead.next
    return trail
