def gen(rng, size):
    n = rng.randint(1, max(1, min(1000, 2 * size)))
    nums = [rng.randint(-10**4, 10**4) for _ in range(n)]
    ops, args = ["NumArray"], [[nums]]
    for _ in range(size):
        if rng.random() < 0.45:
            ops.append("update")
            args.append([rng.randrange(n), rng.randint(-10**4, 10**4)])
        else:
            l = rng.randrange(n)
            ops.append("sum_range")
            args.append([l, rng.randrange(l, n)])
    return {"ops": ops, "args": args}
