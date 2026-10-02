from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        a, b = (nums1, nums2) if len(nums1) <= len(nums2) else (nums2, nums1)
        m, n = len(a), len(b); half = (m+n+1)//2; lo, hi = 0, m
        while lo <= hi:
            i = (lo+hi)//2; j = half - i
            al = a[i-1] if i else float('-inf'); ar = a[i] if i < m else float('inf')
            bl = b[j-1] if j else float('-inf'); br = b[j] if j < n else float('inf')
            if al <= br and bl <= ar:
                if (m+n) % 2: return float(max(al, bl))
                return (max(al, bl) + min(ar, br)) / 2
            if al > br: hi = i-1
            else: lo = i+1
