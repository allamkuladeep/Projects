def gen(rng, size):
    n = rng.randint(1, max(1, min(1000, 2 * size)))
    ops, args = ["FenwickTree"], [[n]]
    for _ in range(size):
        i = rng.randrange(n)
        if rng.random() < 0.5:
            ops.append("add")
            args.append([i, rng.randint(-10**4, 10**4)])
        else:
            ops.append("prefix_sum")
            args.append([i])
    return {"ops": ops, "args": args}
