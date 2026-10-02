def gen(rng, size):
    return {"n": rng.getrandbits(size) if size else 0}
