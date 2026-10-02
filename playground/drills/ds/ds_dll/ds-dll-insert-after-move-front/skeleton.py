from typing import List, Optional
from core.structures import ListNode, TreeNode


class _Node:
    __slots__ = ("key", "prev", "next")

    def __init__(self, key=None):
        self.key = key
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = _Node()
        self.tail = _Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.nodes = {}

    def _insert_between(self, a, b, node):
        node.prev, node.next = a, b
        a.next = node
        b.prev = node

    def _unlink(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def insert_tail(self, key):
        if key in self.nodes:
            return False
        node = self.nodes[key] = _Node(key)
        self._insert_between(self.tail.prev, self.tail, node)
        return True

    def insert_after(self, target, key):
        t = self.nodes.get(target)
        if t is None or key in self.nodes:
            return False
        node = self.nodes[key] = _Node(key)
        # TODO: splice node in between t and t.next
        raise NotImplementedError("TODO: insert after target")

    def move_to_front(self, key):
        node = self.nodes.get(key)
        if node is None:
            return False
        # TODO: unlink node, then insert it between the head sentinel and head.next
        raise NotImplementedError("TODO: move the node to the front")

    def to_list(self):
        out, cur = [], self.head.next
        while cur is not self.tail:
            out.append(cur.key)
            cur = cur.next
        return out

    def to_list_reverse(self):
        out, cur = [], self.tail.prev
        while cur is not self.head:
            out.append(cur.key)
            cur = cur.prev
        return out
