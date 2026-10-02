from typing import List, Optional
from core.structures import ListNode, TreeNode


def has_cycle(head: Optional[ListNode]) -> bool:
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            # TODO: the pointers met inside a loop -- return the answer for that case
            raise NotImplementedError("TODO: report the cycle")
    # TODO: fast ran off the end of the list -- return the answer for that case
    return None
