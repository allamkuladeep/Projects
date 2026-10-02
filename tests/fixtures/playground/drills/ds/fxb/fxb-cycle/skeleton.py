from typing import List, Optional
from core.structures import ListNode, TreeNode


def cycle_start(head: Optional[ListNode]) -> Optional[ListNode]:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            # TODO: restart one pointer at head and step both until they meet
            raise NotImplementedError("TODO: find the cycle entry")
    return None
