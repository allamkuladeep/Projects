from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def lengthOfLongestSubstring(self, s):
        last = {}; l = best = 0
        for r, ch in enumerate(s):
            if ch in last and last[ch] >= l: l = last[ch] + 1
            last[ch] = r; best = max(best, r - l + 1)
        return best
