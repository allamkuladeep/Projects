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
    n = max(3, size)
    hi = rng.choice([n + 5, 10**6])
    keys = rng.sample(range(-hi, hi + 1), n)
    direction = rng.choice(("left_right", "right_left"))
    a, b, c = sorted(keys[:3])
    # left_right needs root.left.right; right_left needs root.right.left
    first = [c, a, b] if direction == "left_right" else [a, c, b]
    root = None
    for k in first + keys[3:]:
        root = _insert(root, k)
    return {"root": to_tree_list(root), "direction": direction}
