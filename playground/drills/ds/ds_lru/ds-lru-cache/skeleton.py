from typing import List, Optional
from core.structures import ListNode, TreeNode


class _Node:
    __slots__ = ("key", "val", "prev", "next")

    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.map = {}                          # key -> node
        self.head, self.tail = _Node(), _Node()  # head.next = most recent, tail.prev = least recent
        self.head.next, self.tail.prev = self.tail, self.head

    def _unlink(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _push_front(self, node):
        node.prev, node.next = self.head, self.head.next
        self.head.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        node = self.map.get(key)
        if node is None:
            return -1
        # TODO: a hit makes the key most recent: move its node to the front, then return its value
        raise NotImplementedError("TODO: refresh recency on get")

    def put(self, key: int, value: int) -> None:
        node = self.map.get(key)
        if node is not None:
            # TODO: overwrite the value and move the node to the front
            raise NotImplementedError("TODO: update an existing key")
        if len(self.map) == self.cap:
            # TODO: evict the least recently used node (tail.prev) from the list and the map
            raise NotImplementedError("TODO: evict the LRU entry")
        node = _Node(key, value)
        self.map[key] = node
        self._push_front(node)
