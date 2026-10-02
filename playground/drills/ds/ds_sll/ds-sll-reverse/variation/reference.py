from typing import List, Optional
from core.structures import ListNode, TreeNode


def reverse_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
    if head is None or head.next is None:
        return head
    new_head = reverse_recursive(head.next)
    head.next.next = head        # head.next is now the tail of the reversed rest
    head.next = None
    return new_head
