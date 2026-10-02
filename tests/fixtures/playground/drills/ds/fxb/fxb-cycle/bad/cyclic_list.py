from core.structures import ListNode


def build(values):
    # returns a list whose tail points back to its head (used with a return_type "list" spec)
    nodes = [ListNode(v) for v in values] or [ListNode(0)]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    nodes[-1].next = nodes[0]
    return nodes[0]
