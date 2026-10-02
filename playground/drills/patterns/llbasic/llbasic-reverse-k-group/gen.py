def gen(rng, size):
    head = [rng.randint(-100, 100) for _ in range(size)]
    k = rng.choice([1, 2, 3, rng.randint(1, size + 1), size + 1])
    return {"head": head, "k": max(1, k)}
