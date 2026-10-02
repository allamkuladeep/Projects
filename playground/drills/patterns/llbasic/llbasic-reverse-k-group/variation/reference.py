from typing import List, Optional
from core.structures import ListNode, TreeNode


def reverse_between(head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    prev = dummy
    for _ in range(left - 1):
        prev = prev.next
    cur = prev.next
    for _ in range(right - left):
        moved = cur.next
        cur.next = moved.next
        moved.next = prev.next
        prev.next = moved
    return dummy.next
