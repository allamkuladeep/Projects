def _num(rng, n, nines):
    if n == 1:
        return [rng.randint(0, 9)]
    digits = [9 if nines else rng.randint(0, 9) for _ in range(n - 1)]
    return [rng.randint(1, 9)] + digits          # most significant (first) digit is non-zero


def gen(rng, size):
    total = max(2, size)
    a = rng.randint(1, total - 1)
    nines = rng.random() < 0.2
    return {"l1": _num(rng, a, nines), "l2": _num(rng, total - a, nines)}
