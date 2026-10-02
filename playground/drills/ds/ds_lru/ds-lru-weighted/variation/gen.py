def gen(rng, size):
    cap = rng.randint(1, 12)
    pool = list(range(rng.randint(1, 41)))
    ops, args = ["EvictingLRUCache"], [[cap]]
    for _ in range(size):
        r = rng.random()
        k = rng.choice(pool)
        if r < 0.5:
            ops.append("put")
            args.append([k, rng.randint(0, 10**5)])
        elif r < 0.9:
            ops.append("get")
            args.append([k])
        else:
            ops.append("resize")
            args.append([rng.randint(1, 12)])
    return {"ops": ops, "args": args}
