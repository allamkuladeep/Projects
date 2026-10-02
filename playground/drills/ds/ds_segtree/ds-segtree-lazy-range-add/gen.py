def gen(rng, size):
    n = rng.randint(1, max(1, min(1000, 2 * size)))
    nums = [rng.randint(-10**4, 10**4) for _ in range(n)]
    ops, args = ["LazySegmentTree"], [[nums]]
    for _ in range(size):
        l = rng.randrange(n)
        r = rng.randrange(l, n)
        if rng.random() < 0.5:
            ops.append("range_add")
            args.append([l, r, rng.randint(-10**4, 10**4)])
        else:
            ops.append("range_sum")
            args.append([l, r])
    return {"ops": ops, "args": args}
