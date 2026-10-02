from typing import List, Optional
from core.structures import ListNode, TreeNode


def odd_even_list(head: Optional[ListNode]) -> Optional[ListNode]:
    if head is None:
        return None
    odd, even = head, head.next
    even_head = even
    while even and even.next:
        odd.next = even.next
        odd = odd.next
        even.next = odd.next
        even = even.next
    odd.next = even_head
    return head
