from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x); self.next = next; self.random = random

class Solution:
    def copyRandomList(self, head):
        if not head: return None
        m = {None: None}; cur = head
        while cur: m[cur] = Node(cur.val); cur = cur.next
        cur = head
        while cur:
            m[cur].next = m[cur.next]; m[cur].random = m[cur.random]; cur = cur.next
        return m[head]
