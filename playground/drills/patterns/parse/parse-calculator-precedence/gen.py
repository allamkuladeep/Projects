def _sp(rng):
    return " " if rng.random() < 0.2 else ""


def gen(rng, size):
    n = max(1, size)
    parts = [_sp(rng)]
    count = 0
    first = True
    while count < n:
        if not first:
            parts.append(rng.choice("+-") + _sp(rng))
        first = False
        parts.append(str(rng.randint(0, 1000)))
        count += 1
        for _ in range(rng.choice([0, 0, 1, 2, 3])):
            if count >= n:
                break
            op = rng.choice("*/")
            parts.append(_sp(rng) + op + _sp(rng))
            parts.append(str(rng.randint(1, 1000) if op == "/" else rng.randint(0, 1000)))
            count += 1
        parts.append(_sp(rng))
    return {"s": "".join(parts)}
