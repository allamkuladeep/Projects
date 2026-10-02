def gen(rng, size):
    codes = [str(c) for c in range(1, 27)] + ["1", "2"] * 8
    s = list("".join(rng.choices(codes, k=size))[:size])
    for _ in range(rng.choice([0, 0, 1, 3])):
        s[rng.randrange(size)] = "0"
    return {"s": "".join(s)}
