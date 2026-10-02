def gen(rng, size):
    letters = rng.choice(["ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    parts = []
    total = 0
    while total < size:
        k = min(size - total, rng.choice([1, 1, 2, 3, rng.randint(1, 15)]))
        parts.append(rng.choice(letters) * k)
        total += k
    return {"s": "".join(parts)}
