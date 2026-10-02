from typing import List, Optional
from core.structures import ListNode, TreeNode


def is_palindrome(head: Optional[ListNode]) -> bool:
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    prev, cur = None, slow
    while cur is not None:                 # reverse the second half
        nxt = cur.next
        cur.next = prev
        prev, cur = cur, nxt
    a, b = head, prev
    while b is not None:
        if a.val != b.val:
            return False
        a, b = a.next, b.next
    return True
