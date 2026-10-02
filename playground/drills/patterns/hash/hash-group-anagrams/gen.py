def gen(rng, size):
    strs = []
    for _ in range(size):
        n = rng.randint(0, 6)
        strs.append("".join(rng.choice("abcde") for _ in range(n)))
    return {"strs": strs}
