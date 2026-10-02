from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs):
        g = defaultdict(list)
        for s in strs:
            key = [0]*26
            for ch in s:
                key[ord(ch)-97] += 1
            g[tuple(key)].append(s)
        return list(g.values())
