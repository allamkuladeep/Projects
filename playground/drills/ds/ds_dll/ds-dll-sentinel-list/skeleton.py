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
        self.head = _Node()              # sentinel before the first real node
        self.tail = _Node()              # sentinel after the last real node
        self.head.next = self.tail
        self.tail.prev = self.head
        self.nodes = {}                  # key -> node

    def _insert_between(self, a, b, node):
        # TODO: four pointer writes -- node.prev, node.next, a.next, b.prev
        raise NotImplementedError("TODO: link node between a and b")

    def _unlink(self, node):
        # TODO: two pointer writes -- make node.prev and node.next point at each other
        raise NotImplementedError("TODO: unlink node")

    def insert_head(self, key):
        if key in self.nodes:
            return False
        node = self.nodes[key] = _Node(key)
        self._insert_between(self.head, self.head.next, node)
        return True

    def insert_tail(self, key):
        if key in self.nodes:
            return False
        node = self.nodes[key] = _Node(key)
        self._insert_between(self.tail.prev, self.tail, node)
        return True

    def delete(self, key):
        node = self.nodes.pop(key, None)
        if node is None:
            return False
        self._unlink(node)
        return True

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

    def size(self):
        return len(self.nodes)
