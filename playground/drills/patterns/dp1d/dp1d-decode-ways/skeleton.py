from typing import List, Optional
from core.structures import ListNode, TreeNode


MOD = 1_000_000_007


def num_decodings(s: str) -> int:
    two_back, one_back = 0, 1     # ways[i-2], ways[i-1]; ways[0] = 1 (empty prefix)
    for i in range(1, len(s) + 1):
        ways = 0
        # TODO: add one_back when s[i-1] is a valid single code, two_back when s[i-2:i] is in "10".."26"
        raise NotImplementedError("TODO: count the ways for the prefix of length i")
        two_back, one_back = one_back, ways % MOD
    return one_back
