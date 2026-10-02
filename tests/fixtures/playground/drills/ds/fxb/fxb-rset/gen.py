def gen(rng, size):
    ops, args, live = ["RandomizedSet"], [[]], set()
    for _ in range(max(0, size - 1)):      # len(ops) == max(1, size) <= 2000
        r = rng.random()
        if live and r < 0.25:
            ops.append("get_random")
            args.append([])
            continue
        v = rng.randint(0, 20)
        if r < 0.65:
            ops.append("insert")
            live.add(v)
        else:
            ops.append("remove")
            live.discard(v)
        args.append([v])
    return {"ops": ops, "args": args}
