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
            # TODO: stop if ch is not a child; otherwise step down and stop at the first END marker
            raise NotImplementedError("TODO: walk the trie; on END set repl = word[:i + 1]")
        out.append(repl)
    return " ".join(out)
