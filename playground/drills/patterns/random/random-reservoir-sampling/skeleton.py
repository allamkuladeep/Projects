from typing import List, Optional
from core.structures import ListNode, TreeNode
import random
def reservoir_sample(stream: List[int], k: int, rng: random.Random) -> List[int]:
    res = []
    for i, x in enumerate(stream):
        if i < k:
            res.append(x)
        else:
            # TODO: j = rng.randint(0, i); when j < k, x replaces res[j]
            raise NotImplementedError("TODO: keep x with probability k / (i + 1)")
    return res
