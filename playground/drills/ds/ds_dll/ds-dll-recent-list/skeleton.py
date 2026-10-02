from typing import List, Optional
from core.structures import ListNode, TreeNode


class _Node:
    __slots__ = ("key", "prev", "next")

    def __init__(self, key=None):
        self.key = key
        self.prev = None
        self.next = None


class RecentList:
    def __init__(self, capacity):
        self.cap = capacity
        self.head = _Node()
        self.tail = _Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.nodes = {}

    def _push_front(self, node):
        a, b = self.head, self.head.next
        node.prev, node.next = a, b
        a.next = node
        b.prev = node

    def _unlink(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def touch(self, key):
        node = self.nodes.get(key)
        if node is not None:
            # TODO: known key -- move its node to the front, return None
            raise NotImplementedError("TODO: move to front")
        node = self.nodes[key] = _Node(key)
        self._push_front(node)
        if len(self.nodes) > self.cap:
            # TODO: evict the least recent node (tail.prev): unlink it, drop it from the dict, return its key
            raise NotImplementedError("TODO: evict from the back")
        return None

    def remove(self, key):
        node = self.nodes.pop(key, None)
        if node is None:
            return False
        self._unlink(node)
        return True

    def items(self):
        out, cur = [], self.head.next
        while cur is not self.tail:
            out.append(cur.key)
            cur = cur.next
        return out

    def size(self):
        return len(self.nodes)
