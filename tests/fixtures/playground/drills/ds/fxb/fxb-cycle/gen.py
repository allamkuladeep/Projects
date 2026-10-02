def gen(rng, size):
    values = [rng.randint(-1000, 1000) for _ in range(size)]
    pos = rng.randint(-1, size - 1) if size else -1
    return {"head": {"values": values, "pos": pos}}
