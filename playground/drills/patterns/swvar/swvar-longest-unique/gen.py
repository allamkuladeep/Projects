def gen(rng, size):
    alpha = "abcdefghijklmnopqrstuvwxyz"[:rng.choice([1, 3, 8, 26])]
    return {"s": "".join(rng.choice(alpha) for _ in range(size))}
