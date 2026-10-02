from typing import List, Optional
from core.structures import ListNode, TreeNode


def rotate_right(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    if head is None:
        return None
    n, tail = 1, head
    while tail.next:
        n += 1
        tail = tail.next
    k %= n
    if k == 0:
        return head
    new_tail = head
    for _ in range(n - k - 1):
        new_tail = new_tail.next
    new_head = new_tail.next
    tail.next = head
    new_tail.next = None
    return new_head
