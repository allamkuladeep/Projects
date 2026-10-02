def gen(rng, size):
    k = rng.choice([1, 2, rng.randint(1, 100)])
    ops, args = ["RingBuffer"], [[k]]
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.5:
            ops.append("write"); args.append([rng.randint(-10**9, 10**9)])
        elif r < 0.8:
            ops.append("read"); args.append([])
        elif r < 0.93:
            ops.append("size"); args.append([])
        else:
            ops.append("snapshot"); args.append([])
    return {"ops": ops, "args": args}
