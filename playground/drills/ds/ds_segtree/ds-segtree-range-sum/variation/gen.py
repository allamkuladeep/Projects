def gen(rng, size):
    n = rng.randint(1, max(1, min(1000, 2 * size)))
    nums = [rng.randint(-10**4, 10**4) for _ in range(n)]
    ops, args = ["MinSegmentTree"], [[nums]]
    for _ in range(size):
        if rng.random() < 0.45:
            ops.append("update")
            args.append([rng.randrange(n), rng.randint(-10**4, 10**4)])
        else:
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            ops.append("query_min")
            args.append([l, r])
    return {"ops": ops, "args": args}
