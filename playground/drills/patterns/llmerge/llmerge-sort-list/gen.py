def gen(rng, size):
    span = rng.choice([3, 10**5])
    head = [rng.randint(-span, span) for _ in range(size)]
    r = rng.random()
    if r < 0.1:
        head.sort()
    elif r < 0.2:
        head.sort(reverse=True)
    return {"head": head}
