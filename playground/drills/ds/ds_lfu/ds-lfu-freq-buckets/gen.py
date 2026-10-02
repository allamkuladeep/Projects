def gen(rng, size):
    cap = rng.randint(1, 10)
    pool = list(range(rng.randint(1, 3 * cap + 2)))
    hot = pool[: max(1, len(pool) // 4)]
    ops, args = ["LFUCache"], [[cap]]
    for _ in range(size):
        k = rng.choice(hot) if rng.random() < 0.4 else rng.choice(pool)
        r = rng.random()
        if r < 0.4:
            ops.append("put")
            args.append([k, rng.randint(0, 10**5)])
        elif r < 0.75:
            ops.append("get")
            args.append([k])
        elif r < 0.9:
            ops.append("freq")
            args.append([k])
        else:
            ops.append("min_freq")
            args.append([])
    return {"ops": ops, "args": args}
