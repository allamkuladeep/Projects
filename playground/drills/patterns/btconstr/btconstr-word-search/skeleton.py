from typing import List, Optional
from core.structures import ListNode, TreeNode


def exist(board: List[List[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    def dfs(r, c, i):
        if i == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[i]:
            return False
        # TODO: mark (r, c) as used, try the 4 neighbours for word[i + 1:], restore the letter, return the result
        raise NotImplementedError("TODO: mark / explore neighbours / unmark")

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))
