from core.structures import TreeNode, to_tree_list


def _random_tree(rng, n, lo=-1000, hi=1000):
    """Level-order list of a binary tree with n nodes in a random shape (random, skewed, zigzag or complete)."""
    if n == 0:
        return []
    shape = rng.choice(("random", "random", "random", "left", "right", "zigzag", "complete"))
    nodes = [TreeNode(rng.randint(lo, hi)) for _ in range(n)]
    if shape == "complete":
        for i in range(1, n):
            parent = nodes[(i - 1) // 2]
            if i % 2:
                parent.left = nodes[i]
            else:
                parent.right = nodes[i]
    elif shape in ("left", "right", "zigzag"):
        for i in range(1, n):
            side = shape if shape != "zigzag" else ("left" if i % 2 else "right")
            setattr(nodes[i - 1], side, nodes[i])
    else:
        slots = [(nodes[0], "left"), (nodes[0], "right")]
        for i in range(1, n):
            j = rng.randrange(len(slots))
            slots[j], slots[-1] = slots[-1], slots[j]
            parent, side = slots.pop()
            setattr(parent, side, nodes[i])
            slots.append((nodes[i], "left"))
            slots.append((nodes[i], "right"))
    return to_tree_list(nodes[0])


def gen(rng, size):
    return {"root": _random_tree(rng, size)}
