from core.structures import TreeNode, to_tree_list


def _insert(root, k):
    node = TreeNode(k)
    if root is None:
        return node
    cur = root
    while True:
        if k < cur.val:
            if cur.left is None:
                cur.left = node
                return root
            cur = cur.left
        else:
            if cur.right is None:
                cur.right = node
                return root
            cur = cur.right


def gen(rng, size):
    n = max(2, size)
    hi = rng.choice([n + 5, 10**6])
    keys = rng.sample(range(-hi, hi + 1), n)
    direction = rng.choice(("left", "right"))
    a, b = sorted(keys[:2])
    first = [a, b] if direction == "left" else [b, a]   # guarantees the child that gets promoted
    root = None
    for k in first + keys[2:]:
        root = _insert(root, k)
    return {"root": to_tree_list(root), "direction": direction}
