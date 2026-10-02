from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import defaultdict, deque


def ladder_length(begin_word: str, end_word: str, word_list: List[str]) -> int:
    words = set(word_list)
    if end_word not in words:
        return 0
    L = len(begin_word)
    buckets = defaultdict(list)
    for w in words:
        for i in range(L):
            buckets[w[:i] + "*" + w[i + 1:]].append(w)
    seen = {begin_word}
    q = deque([(begin_word, 1)])
    while q:
        word, steps = q.popleft()
        if word == end_word:
            return steps
        for i in range(L):
            key = word[:i] + "*" + word[i + 1:]
            # TODO: enqueue every unseen word in buckets[key] with steps + 1, then clear the bucket
            raise NotImplementedError("TODO: expand through the wildcard bucket")
    return 0
