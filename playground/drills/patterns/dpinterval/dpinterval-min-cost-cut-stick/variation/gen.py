def gen(rng, size):
    top = rng.choice([3, 10, 100])
    return {"values": [rng.randint(1, top) for _ in range(size)]}
