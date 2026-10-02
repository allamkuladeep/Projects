def _sp(rng):
    return " " if rng.random() < 0.2 else ""


def _expr(rng, budget, depth):
    parts = []
    if rng.random() < 0.3:
        parts.append("-" + _sp(rng))
    used = 0
    first = True
    while used < budget or first:
        if not first:
            parts.append(_sp(rng) + rng.choice("+-") + _sp(rng))
        first = False
        room = budget - used
        if depth < 6 and room >= 2 and rng.random() < 0.35:
            text, u = _expr(rng, rng.randint(1, max(1, room // 2)), depth + 1)
            parts.append("(" + _sp(rng) + text + _sp(rng) + ")")
            used += u
        else:
            parts.append(str(rng.randint(0, 10**4)))
            used += 1
        if rng.random() < 0.2:
            break
    return "".join(parts), used


def gen(rng, size):
    n = max(1, size)
    pieces, used = [], 0
    while used < n:
        text, u = _expr(rng, n - used, 0 if not pieces else 1)
        pieces.append(text if not pieces else "(" + text + ")")
        used += u
    return {"s": (_sp(rng) + rng.choice("+-") + _sp(rng)).join(pieces)}
