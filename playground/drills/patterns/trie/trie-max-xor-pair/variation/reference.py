from typing import List, Optional
from core.structures import ListNode, TreeNode
BITS = 16


def maximize_xor(nums: List[int], queries: List[List[int]]) -> List[int]:
    nums = sorted(nums)
    order = sorted(range(len(queries)), key=lambda i: queries[i][1])
    trie = [[0, 0]]
    out = [-1] * len(queries)
    i = 0
    for qi in order:
        x, m = queries[qi]
        while i < len(nums) and nums[i] <= m:
            node = 0
            for b in range(BITS - 1, -1, -1):
                bit = (nums[i] >> b) & 1
                if trie[node][bit] == 0:
                    trie.append([0, 0])
                    trie[node][bit] = len(trie) - 1
                node = trie[node][bit]
            i += 1
        if i == 0:
            continue
        node, cur = 0, 0
        for b in range(BITS - 1, -1, -1):
            bit = (x >> b) & 1
            if trie[node][1 - bit]:
                cur |= 1 << b
                node = trie[node][1 - bit]
            else:
                node = trie[node][bit]
        out[qi] = cur
    return out
