from typing import List, Optional
from core.structures import ListNode, TreeNode


def sort_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """Return the list sorted ascending."""
    pass


def merge_two(a: Optional[ListNode], b: Optional[ListNode]) -> Optional[ListNode]:
    """Given helper: merge two sorted lists by rewiring."""
    tail = dummy = ListNode(0)
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a if a else b
    return dummy.next
