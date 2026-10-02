from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def longestCommonPrefix(self, strs):
        if not strs: return ""
        for j, ch in enumerate(strs[0]):
            for s in strs[1:]:
                if j >= len(s) or s[j] != ch: return strs[0][:j]
        return strs[0]
