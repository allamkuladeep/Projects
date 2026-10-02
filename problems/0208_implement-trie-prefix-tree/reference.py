from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Trie:
    def __init__(self): self.root = {}
    def insert(self, word):
        n = self.root
        for ch in word: n = n.setdefault(ch, {})
        n['$'] = True
    def _walk(self, s):
        n = self.root
        for ch in s:
            if ch not in n: return None
            n = n[ch]
        return n
    def search(self, word):
        n = self._walk(word); return bool(n and '$' in n)
    def startsWith(self, prefix): return self._walk(prefix) is not None
