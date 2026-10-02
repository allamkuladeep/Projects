def gen(rng, size):
    x = rng.choice([0, rng.randint(0, 2**31 - 1)])
    names = ["set", "clear", "toggle", "test"]
    ops = [[rng.choice(names), rng.randint(0, 30)] for _ in range(size)]
    return {"x": x, "ops": ops}
