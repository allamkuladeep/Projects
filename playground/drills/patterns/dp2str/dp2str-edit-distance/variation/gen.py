def gen(rng, size):
    alpha = rng.choice(["ab", "abcd", "abcdefghijklmnopqrstuvwxyz"])
    a = "".join(rng.choices(alpha, k=size))
    b = "".join(rng.choices(alpha, k=rng.randint(0, size)))
    return {"a": a, "b": b}
