def gen(rng, size):
    ops, args = ["DynArray"], [[]]
    n = 0
    for _ in range(max(0, size - 1)):
        r = rng.random()
        v = rng.randint(-10**9, 10**9)
        if r < 0.3:
            ops.append("append"); args.append([v]); n += 1
        elif r < 0.6:
            i = rng.randint(-1, n + 1)
            ops.append("insert"); args.append([i, v])
            if 0 <= i <= n:
                n += 1
        elif r < 0.75:
            ops.append("get"); args.append([rng.randint(-1, n + 1)])
        elif r < 0.9:
            ops.append("set"); args.append([rng.randint(-1, n + 1), v])
        elif r < 0.95:
            ops.append("size"); args.append([])
        else:
            ops.append("capacity"); args.append([])
    return {"ops": ops, "args": args}
