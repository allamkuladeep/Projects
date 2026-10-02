from typing import List, Optional
from core.structures import ListNode, TreeNode


class SinglyLinkedList:
    def __init__(self):
        self.dummy = ListNode()          # sentinel: dummy.next is the real head
        self.tail = self.dummy
        self.n = 0

    def insert_head(self, x):
        node = ListNode(x, self.dummy.next)
        self.dummy.next = node
        if self.tail is self.dummy:
            self.tail = node
        self.n += 1

    def insert_tail(self, x):
        node = ListNode(x)
        self.tail.next = node
        self.tail = node
        self.n += 1

    def _prev_of(self, i):
        prev = self.dummy
        for _ in range(i):
            prev = prev.next
        return prev                      # the node just before index i

    def insert_at(self, i, x):
        if not 0 <= i <= self.n:
            return False
        prev = self._prev_of(i)
        # TODO: link a new node between prev and prev.next; move the tail if prev was the tail; grow n
        raise NotImplementedError("TODO: splice the new node in after prev")

    def _unlink_after(self, prev):
        node = prev.next
        # TODO: bypass node (prev.next = node.next), fix the tail if node was the tail, shrink n
        raise NotImplementedError("TODO: unlink prev.next")

    def delete_value(self, x):
        prev = self.dummy
        while prev.next is not None:
            if prev.next.val == x:
                self._unlink_after(prev)
                return True
            prev = prev.next
        return False

    def delete_index(self, i):
        if not 0 <= i < self.n:
            return None
        return self._unlink_after(self._prev_of(i))

    def search(self, x):
        cur, i = self.dummy.next, 0
        while cur is not None:
            if cur.val == x:
                return i
            cur, i = cur.next, i + 1
        return -1

    def to_list(self):
        out, cur = [], self.dummy.next
        while cur is not None:
            out.append(cur.val)
            cur = cur.next
        return out

    def size(self):
        return self.n
