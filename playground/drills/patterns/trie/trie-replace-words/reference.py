from typing import List, Optional
from core.structures import ListNode, TreeNode
def replace_words(dictionary: List[str], sentence: str) -> str:
    END = "$"
    trie = {}
    for root in dictionary:
        node = trie
        for ch in root:
            node = node.setdefault(ch, {})
        node[END] = True
    out = []
    for word in sentence.split(" "):
        node, repl = trie, word
        for i, ch in enumerate(word):
            if ch not in node:
                break
            node = node[ch]
            if END in node:
                repl = word[:i + 1]
                break
        out.append(repl)
    return " ".join(out)
