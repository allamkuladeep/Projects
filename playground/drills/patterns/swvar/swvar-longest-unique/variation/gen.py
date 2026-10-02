def gen(rng, size):
    alpha = "abcdefghijklmnopqrstuvwxyz"[:rng.choice([2, 4, 8, 26])]
    s = "".join(rng.choice(alpha) for _ in range(size))
    return {"s": s, "k": rng.randint(1, min(26, len(alpha) + 1))}
