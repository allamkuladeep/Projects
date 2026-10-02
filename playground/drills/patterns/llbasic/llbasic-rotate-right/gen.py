def gen(rng, size):
    head = [rng.randint(-100, 100) for _ in range(size)]
    k = rng.choice([0, rng.randint(0, size + 2), size, 2 * 10**9, rng.randint(0, 2 * 10**9)])
    return {"head": head, "k": k}
