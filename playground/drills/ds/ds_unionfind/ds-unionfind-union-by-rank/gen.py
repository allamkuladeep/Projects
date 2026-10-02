def gen(rng, size):
    n = rng.randint(1, max(1, min(1000, size)))
    ops, args = ["UnionFind"], [[n]]
    for _ in range(size):
        r = rng.random()
        if r < 0.45:
            ops.append("union")
            args.append([rng.randrange(n), rng.randrange(n)])
        elif r < 0.65:
            ops.append("find")
            args.append([rng.randrange(n)])
        elif r < 0.85:
            ops.append("connected")
            args.append([rng.randrange(n), rng.randrange(n)])
        else:
            ops.append("rank")
            args.append([rng.randrange(n)])
    return {"ops": ops, "args": args}
