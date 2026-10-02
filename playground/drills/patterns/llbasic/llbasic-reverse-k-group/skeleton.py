from typing import List, Optional
from core.structures import ListNode, TreeNode


def reverse_k_group(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    group_prev = dummy
    while True:
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if kth is None:
                return dummy.next           # fewer than k nodes left
        group_next = kth.next
        # TODO: reverse the k nodes after group_prev so the first one ends up pointing at group_next,
        #       then set group_prev.next = kth and move group_prev to the old first node
        raise NotImplementedError("TODO: reverse one group and reconnect it")
