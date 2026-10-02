def gen(rng, size):
    cap = rng.randint(1, 16)
    ops, args = ["ChainingHashMap"], [[cap]]
    pool = [rng.randint(-10**6, 10**6) for _ in range(size // 4 + 1)]
    for _ in range(size):
        r = rng.random()
        k = rng.choice(pool) if rng.random() < 0.85 else rng.randint(-10**6, 10**6)
        if r < 0.4:
            ops.append("put")
            args.append([k, rng.randint(0, 10**9)])
        elif r < 0.65:
            ops.append("get")
            args.append([k])
        elif r < 0.85:
            ops.append("remove")
            args.append([k])
        elif r < 0.95:
            ops.append("size")
            args.append([])
        else:
            ops.append("bucket_lengths")
            args.append([])
    return {"ops": ops, "args": args}
