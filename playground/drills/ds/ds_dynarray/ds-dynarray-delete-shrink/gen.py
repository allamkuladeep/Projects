def gen(rng, size):
    ops, args = ["DynArray"], [[]]
    n = 0
    steps = max(0, size - 1)
    for k in range(steps):
        p_append = 0.7 if k < steps // 2 else 0.25      # grow first, then drain to exercise shrinking
        r = rng.random()
        if r < p_append:
            ops.append("append"); args.append([rng.randint(-10**9, 10**9)]); n += 1
            continue
        r = rng.random()
        if r < 0.4:
            i = rng.randint(-1, n)
            ops.append("delete_at"); args.append([i])
            if 0 <= i < n:
                n -= 1
        elif r < 0.7:
            ops.append("pop"); args.append([])
            n = max(0, n - 1)
        elif r < 0.85:
            ops.append("get"); args.append([rng.randint(-1, n + 1)])
        elif r < 0.92:
            ops.append("size"); args.append([])
        else:
            ops.append("capacity"); args.append([])
    return {"ops": ops, "args": args}
