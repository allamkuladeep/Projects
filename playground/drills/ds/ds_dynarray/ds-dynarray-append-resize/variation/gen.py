def gen(rng, size):
    ops, args = ["GrowableArray"], [[]]
    n = 0
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.55:
            ops.append("append"); args.append([rng.randint(-10**9, 10**9)]); n += 1
        elif r < 0.62:
            ops.append("reserve"); args.append([rng.randint(0, 2 * size + 5)])
        elif r < 0.8:
            ops.append("get"); args.append([rng.randint(-1, n + 1)])
        elif r < 0.9:
            ops.append("size"); args.append([])
        else:
            ops.append("capacity"); args.append([])
    return {"ops": ops, "args": args}
