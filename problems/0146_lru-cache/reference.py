from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class _N:
    __slots__ = ('k','v','p','n')
    def __init__(self, k=0, v=0): self.k, self.v, self.p, self.n = k, v, None, None

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity; self.m = {}
        self.h = _N(); self.t = _N(); self.h.n = self.t; self.t.p = self.h
    def _unlink(self, x): x.p.n = x.n; x.n.p = x.p
    def _front(self, x): x.n = self.h.n; x.p = self.h; self.h.n.p = x; self.h.n = x
    def get(self, key):
        if key not in self.m: return -1
        x = self.m[key]; self._unlink(x); self._front(x); return x.v
    def put(self, key, value):
        if key in self.m:
            x = self.m[key]; x.v = value; self._unlink(x); self._front(x); return
        if len(self.m) == self.cap:
            lru = self.t.p; self._unlink(lru); del self.m[lru.k]
        x = _N(key, value); self.m[key] = x; self._front(x)
