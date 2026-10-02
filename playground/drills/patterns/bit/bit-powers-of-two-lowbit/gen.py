def gen(rng, size):
    x = rng.getrandbits(size) if size else 0
    return {"x": x}
