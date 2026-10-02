def gen(rng, size):
    alpha = rng.choice(["ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    return {"s": "".join(rng.choices(alpha, k=size))}
