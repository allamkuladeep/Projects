from typing import List, Optional
from core.structures import ListNode, TreeNode


def merge_two(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = tail = ListNode()            # tail is the last node of the merged part
    while l1 is not None and l2 is not None:
        if l1.val <= l2.val:
            tail.next, l1 = l1, l1.next
        else:
            # TODO: attach l2's front node and advance l2
            raise NotImplementedError("TODO: take the node from l2")
        tail = tail.next
    # TODO: attach whichever list still has nodes
    return dummy.next
