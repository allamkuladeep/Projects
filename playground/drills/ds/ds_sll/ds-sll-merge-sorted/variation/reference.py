from typing import List, Optional
from core.structures import ListNode, TreeNode


def remove_duplicates(head: Optional[ListNode]) -> Optional[ListNode]:
    cur = head
    while cur is not None and cur.next is not None:
        if cur.next.val == cur.val:
            cur.next = cur.next.next
        else:
            cur = cur.next
    return head
