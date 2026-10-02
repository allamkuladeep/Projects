from typing import List, Optional
from core.structures import ListNode, TreeNode


def middle_node(head: Optional[ListNode]) -> Optional[ListNode]:
    slow = fast = head
    while fast is not None and fast.next is not None:
        # TODO: advance slow by one node
        fast = fast.next.next    # fast moves two nodes per step
    return slow
