def gen(rng, size):
    span = rng.choice([3, 100])
    head = [rng.randint(-span, span) for _ in range(size)]
    x = rng.randint(-span - 1, span + 1)
    return {"head": head, "x": x}
