def _sp(rng):
    return " " if rng.random() < 0.15 else ""


def _expr(rng, budget, depth):
    """Returns (text, numbers used); uses at least one number."""
    parts = []
    used = 0
    first = True
    while used < budget or first:
        if not first:
            parts.append(_sp(rng) + rng.choice("+-") + _sp(rng))
        first = False
        room = budget - used
        if depth < 4 and room >= 3 and rng.random() < 0.3:
            text, u = _expr(rng, rng.randint(1, max(1, room // 2)), depth + 1)
            parts.append("(" + text + ")")
            used += u
        else:
            parts.append(str(rng.randint(0, 1000)))
            used += 1
        for _ in range(rng.choice([0, 0, 1, 2])):
            op = rng.choice("*/")
            parts.append(_sp(rng) + op + _sp(rng))
            parts.append(str(rng.randint(1, 9)))
            used += 1
        if rng.random() < 0.25:
            break
    return "".join(parts), used


def gen(rng, size):
    n = max(1, size)
    pieces, used = [], 0
    while used < n:
        text, u = _expr(rng, n - used, 0)
        pieces.append(text)
        used += u
    return {"s": (_sp(rng) + "+" + _sp(rng)).join(pieces)}
