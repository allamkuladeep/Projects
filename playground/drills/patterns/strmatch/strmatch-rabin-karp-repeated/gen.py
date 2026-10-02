def gen(rng, size):
    alpha = rng.choice(["AC", "ACGT", "ACGT"])
    s = "".join(rng.choice(alpha) for _ in range(size))
    k = rng.choice([1, 2, 5, 10, rng.randint(1, 20)])
    return {"s": s, "k": k}
