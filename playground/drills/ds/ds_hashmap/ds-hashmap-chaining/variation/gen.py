def gen(rng, size):
    cap = rng.randint(1, 16)
    ops, args = ["ChainingHashSet"], [[cap]]
    pool = [rng.randint(-10**6, 10**6) for _ in range(size // 4 + 1)]
    for _ in range(size):
        r = rng.random()
        k = rng.choice(pool) if rng.random() < 0.85 else rng.randint(-10**6, 10**6)
        if r < 0.4:
            ops.append("add")
        elif r < 0.6:
            ops.append("remove")
        elif r < 0.9:
            ops.append("contains")
        else:
            ops.append("size")
            args.append([])
            continue
        args.append([k])
    return {"ops": ops, "args": args}
