from typing import List, Optional
from core.structures import ListNode, TreeNode

from core.structures import to_linked


def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    if not lists:
        return None
    k = len(lists)
    step = 1
    while step < k:
        for i in range(0, k - step, 2 * step):
            lists[i] = merge_two(lists[i], lists[i + step])
        step *= 2
    return lists[0]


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


def merge_k(lists: List[List[int]]) -> Optional[ListNode]:
    """Test glue -- keep as is: builds one ListNode chain per input list and calls merge_k_lists."""
    return merge_k_lists([to_linked(values) for values in lists])
