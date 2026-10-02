def gen(rng, size):
    vals = [rng.randint(-10**5, 10**5) for _ in range(size)]
    pos = -1
    if size and rng.random() < 0.6:
        pos = rng.randrange(size)
    return {"head": {"values": vals, "pos": pos}}
