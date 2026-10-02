def gen(rng, size):
    ops, args = ["DynArray"], [[]]
    n = 0
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.6:
            ops.append("append"); args.append([rng.randint(-10**9, 10**9)]); n += 1
        elif r < 0.8:
            ops.append("get"); args.append([rng.randint(-1, n + 1)])
        elif r < 0.9:
            ops.append("size"); args.append([])
        else:
            ops.append("capacity"); args.append([])
    return {"ops": ops, "args": args}
