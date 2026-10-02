from typing import List, Optional
from core.structures import ListNode, TreeNode
def find_words(board: List[List[str]], words: List[str]) -> List[str]:
    END = "$"
    trie = {}
    for w in words:
        node = trie
        for ch in w:
            node = node.setdefault(ch, {})
        node[END] = w
    R, C = len(board), len(board[0])
    found = []

    def dfs(r: int, c: int, parent: dict) -> None:
        ch = board[r][c]
        node = parent[ch]
        # TODO: record a word ending here (pop END so it is reported once),
        # TODO: mark the cell used, recurse into neighbours whose letter is a child of node, restore the cell,
        # TODO: and prune parent[ch] when node has become empty
        raise NotImplementedError("TODO: trie-guided backtracking step")

    for r in range(R):
        for c in range(C):
            if board[r][c] in trie:
                dfs(r, c, trie)
    return found
