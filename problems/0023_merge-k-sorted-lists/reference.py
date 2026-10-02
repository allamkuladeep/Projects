from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

import heapq
from core.structures import ListNode
class Solution:
    def mergeKLists(self, lists):
        h = [(l.val, i, l) for i, l in enumerate(lists) if l]; heapq.heapify(h)
        d = t = ListNode()
        while h:
            v, i, node = heapq.heappop(h)
            t.next = node; t = node
            if node.next: heapq.heappush(h, (node.next.val, i, node.next))
        return d.next
