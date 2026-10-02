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
    # TODO: walk to the new tail (node n - k - 1), make the node after it the new head,
    #       link the old tail to the old head and cut after the new tail
    raise NotImplementedError("TODO: cut and reconnect")
