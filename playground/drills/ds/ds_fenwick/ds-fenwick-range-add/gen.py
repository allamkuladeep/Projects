def gen(rng, size):
    n = rng.randint(1, max(1, min(1000, 2 * size)))
    nums = [rng.randint(-10**4, 10**4) for _ in range(n)]
    ops, args = ["RangeAddBIT"], [[nums]]
    for _ in range(size):
        if rng.random() < 0.5:
            l = rng.randrange(n)
            r = n - 1 if rng.random() < 0.15 else rng.randrange(l, n)
            ops.append("range_add")
            args.append([l, r, rng.randint(-10**4, 10**4)])
        else:
            ops.append("point_query")
            args.append([rng.randrange(n)])
    return {"ops": ops, "args": args}
