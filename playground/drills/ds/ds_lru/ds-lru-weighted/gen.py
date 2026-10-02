def gen(rng, size):
    cap = rng.randint(1, 50)
    pool = list(range(rng.randint(1, 41)))
    heavy = rng.random() < 0.5
    ops, args = ["WeightedLRUCache"], [[cap]]
    for _ in range(size):
        r = rng.random()
        k = rng.choice(pool)
        if r < 0.45:
            w = rng.randint(1, cap) if heavy else rng.randint(1, max(1, cap // 4))
            ops.append("put")
            args.append([k, rng.randint(0, 10**5), w])
        elif r < 0.85:
            ops.append("get")
            args.append([k])
        else:
            ops.append(rng.choice(["total_weight", "size"]))
            args.append([])
    return {"ops": ops, "args": args}
