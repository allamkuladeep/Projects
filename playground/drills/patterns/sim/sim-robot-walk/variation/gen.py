def gen(rng, size):
    alphabet = rng.choice(["GLR", "GGGLR", "GL", "G"])
    s = "".join(rng.choice(alphabet) for _ in range(size))
    if rng.random() < 0.2 and size % 4 == 0:
        s = "GL" * (size // 2)
    return {"instructions": s}
