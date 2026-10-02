def gen(rng, size):
    cap = rng.randint(1, 10)
    pool = list(range(rng.randint(1, 3 * cap + 2)))
    hot = pool[: max(1, len(pool) // 4)]
    ops, args = ["TieBreakLFU"], [[cap]]
    for _ in range(size):
        k = rng.choice(hot) if rng.random() < 0.4 else rng.choice(pool)
        r = rng.random()
        if r < 0.45:
            ops.append("put")
            args.append([k, rng.randint(0, 10**5)])
        elif r < 0.85:
            ops.append("get")
            args.append([k])
        else:
            ops.append("bucket")
            args.append([rng.randint(1, 8)])
    return {"ops": ops, "args": args}
