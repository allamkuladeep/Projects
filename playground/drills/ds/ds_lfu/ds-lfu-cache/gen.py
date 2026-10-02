def gen(rng, size):
    cap = rng.randint(1, 10)
    pool = list(range(rng.randint(1, 3 * cap + 2)))
    hot = pool[: max(1, len(pool) // 4)]          # skewed access so frequencies differ
    ops, args = ["LFUCache"], [[cap]]
    for _ in range(size):
        k = rng.choice(hot) if rng.random() < 0.4 else rng.choice(pool)
        if rng.random() < 0.5:
            ops.append("put")
            args.append([k, rng.randint(0, 10**5)])
        else:
            ops.append("get")
            args.append([k])
    return {"ops": ops, "args": args}
