from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def longestCommonSubsequence(self, text1, text2):
        n = len(text2); prev = [0]*(n+1)
        for a in text1:
            cur = [0]*(n+1)
            for j in range(1, n+1):
                cur[j] = prev[j-1]+1 if a == text2[j-1] else max(prev[j], cur[j-1])
            prev = cur
        return prev[n]
