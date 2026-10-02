def gen(rng, size):
    return {"fracs": [[rng.randint(-10, 10), rng.randint(1, 10)] for _ in range(size)]}
