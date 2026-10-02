from typing import List, Optional
from core.structures import ListNode, TreeNode


def simplify_path(path: str) -> str:
    stack = []
    for part in path.split("/"):
        if part == "" or part == ".":
            continue
        # TODO: '..' pops a directory when there is one; any other part is pushed
        raise NotImplementedError("TODO: handle '..' and directory names")
    return "/" + "/".join(stack)
