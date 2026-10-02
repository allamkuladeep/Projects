def gen(rng, size):
    cap = rng.randint(1, 10)
    pool = list(range(rng.randint(1, 3 * cap + 2)))
    ops, args = ["LRUCache"], [[cap]]
    for _ in range(size):
        k = rng.choice(pool)
        r = rng.random()
        if r < 0.4:
            ops.append("put")
            args.append([k, rng.randint(0, 10**5)])
        elif r < 0.7:
            ops.append("get")
            args.append([k])
        elif r < 0.82:
            ops.append("delete")
            args.append([k])
        else:
            ops.append("keys")
            args.append([])
    return {"ops": ops, "args": args}
