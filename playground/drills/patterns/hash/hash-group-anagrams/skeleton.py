from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import defaultdict


def group_anagrams(strs: List[str]) -> List[List[str]]:
    groups = defaultdict(list)          # canonical key -> words with that key
    for s in strs:
        # TODO: build a key that all anagrams of s share (for example its sorted letters)
        key = s
        groups[key].append(s)
    return list(groups.values())
