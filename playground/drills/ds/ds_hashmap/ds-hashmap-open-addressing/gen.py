def gen(rng, size):
    cap = rng.randint(1, 16)
    ops, args = ["LinearProbingMap"], [[cap]]
    # a pool somewhat larger than the table so it fills up, collides and wraps around
    pool = [rng.randint(-10**6, 10**6) for _ in range(cap + rng.randint(0, cap))]
    for _ in range(size):
        r = rng.random()
        k = rng.choice(pool) if rng.random() < 0.9 else rng.randint(-10**6, 10**6)
        if r < 0.35:
            ops.append("put")
            args.append([k, rng.randint(0, 10**9)])
            continue
        if r < 0.55:
            ops.append("get")
        elif r < 0.75:
            ops.append("remove")
        elif r < 0.93:
            ops.append("slot_of")
        else:
            ops.append("size")
            args.append([])
            continue
        args.append([k])
    return {"ops": ops, "args": args}
