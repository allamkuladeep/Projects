def gen(rng, size):
    n = rng.randint(1, max(1, min(1000, size)))
    ops, args = ["ComponentTracker"], [[n]]
    for _ in range(size):
        r = rng.random()
        if r < 0.5:
            ops.append("union")
            args.append([rng.randrange(n), rng.randrange(n)])
        elif r < 0.65:
            ops.append("count")
            args.append([])
        elif r < 0.9:
            ops.append("size_of")
            args.append([rng.randrange(n)])
        else:
            ops.append("largest")
            args.append([])
    return {"ops": ops, "args": args}
