from typing import List, Optional
from core.structures import ListNode, TreeNode


def get_intersection_node(head_a: Optional[ListNode], head_b: Optional[ListNode]) -> Optional[ListNode]:
    pa, pb = head_a, head_b
    while pa is not pb:
        # TODO: step each pointer; at the end of its list, jump to the other list's head
        raise NotImplementedError("TODO: advance pa and pb")
    return pa


def _build(values, tail=None):
    head = tail
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def intersect(a_prefix: List[int], b_prefix: List[int], common: List[int]) -> int:
    """Test glue -- keep as is. Builds A = a_prefix + common and B = b_prefix + common
    (sharing the common nodes), calls get_intersection_node and reports the returned
    node's position in A (-1 for None, -2 for a node that is not the intersection)."""
    shared = _build(common)
    head_a = _build(a_prefix, shared)
    head_b = _build(b_prefix, shared)
    node = get_intersection_node(head_a, head_b)
    if node is None:
        return -1
    pos, cur = 0, head_a
    while cur is not None and pos <= len(a_prefix):
        if cur is node:
            return pos if pos == len(a_prefix) else -2
        cur, pos = cur.next, pos + 1
    return -2
