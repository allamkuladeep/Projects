def gen(rng, size):
    n = max(1, size)
    shape = rng.choice(["random", "rho", "rho"])
    if shape == "random":
        nxt = [rng.randrange(n) for _ in range(n)]
        start = rng.randrange(n)
    else:
        order = list(range(n))
        rng.shuffle(order)
        tail = rng.randint(0, n - 1)
        nxt = [0] * n
        for a, b in zip(order, order[1:]):
            nxt[a] = b
        nxt[order[-1]] = order[tail]
        start = order[0]
    return {"nxt": nxt, "start": start}
