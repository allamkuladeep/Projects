from typing import List, Optional
from core.structures import ListNode, TreeNode


KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


def letter_combinations(digits: str) -> List[str]:
    if not digits:
        return []
    res, path = [], []

    def backtrack(i):
        if i == len(digits):
            res.append("".join(path))
            return
        for ch in KEYS[digits[i]]:
            # TODO: choose ch, explore position i + 1, unchoose
            raise NotImplementedError("TODO: choose / explore / unchoose")

    backtrack(0)
    return res
