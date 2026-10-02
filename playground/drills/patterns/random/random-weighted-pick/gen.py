def gen(rng, size):
    n = rng.randint(1, min(1000, max(1, size)))
    zero_rate = rng.choice([0.0, 0.3, 0.8])
    w = [0 if rng.random() < zero_rate else rng.randint(1, 10**5) for _ in range(n)]
    if not any(w):
        w[rng.randrange(n)] = rng.randint(1, 10**5)
    ops, args = ["WeightedPicker"], [[w]]
    for _ in range(size - 1):
        ops.append("pick_index")
        args.append([])
    return {"ops": ops, "args": args}
