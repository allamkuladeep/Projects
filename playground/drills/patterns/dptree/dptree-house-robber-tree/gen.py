from collections import deque


def _tree(rng, n, lo, hi):
    """Random binary tree with n nodes in LeetCode level order (trailing nulls trimmed)."""
    if n == 0:
        return []
    left, right = [-1] * n, [-1] * n
    shape = rng.random()
    slots = [(0, 0), (0, 1)]
    for v in range(1, n):
        if shape < 0.15:
            idx = len(slots) - 1 - rng.randrange(min(2, len(slots)))   # long, thin trees
        else:
            idx = int(rng.random() * len(slots))
        p, side = slots[idx]
        slots[idx] = slots[-1]
        slots.pop()
        if side == 0:
            left[p] = v
        else:
            right[p] = v
        slots.append((v, 0))
        slots.append((v, 1))
    vals = rng.choices(range(lo, hi + 1), k=n)
    out = [vals[0]]
    q = deque([0])
    while q:
        u = q.popleft()
        for c in (left[u], right[u]):
            if c < 0:
                out.append(None)
            else:
                out.append(vals[c])
                q.append(c)
    while out and out[-1] is None:
        out.pop()
    return out


def gen(rng, size):
    hi = rng.choice([1, 100, 10**4])
    return {"root": _tree(rng, size, 0, hi)}
