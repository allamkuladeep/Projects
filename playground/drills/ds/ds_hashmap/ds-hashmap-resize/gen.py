def gen(rng, size):
    ops, args = ["ResizingHashMap"], [[]]
    span = rng.choice([64, 1000, 10**6])        # small spans force heavy collisions
    keys = []
    for _ in range(size):
        r = rng.random()
        if r < 0.45:
            k = rng.choice(keys) if keys and rng.random() < 0.2 else rng.randint(-span, span)
            keys.append(k)
            ops.append("put")
            args.append([k, rng.randint(0, 10**9)])
            continue
        k = rng.choice(keys) if keys and rng.random() < 0.8 else rng.randint(-span, span)
        if r < 0.6:
            ops.append("get")
        elif r < 0.72:
            ops.append("remove")
        elif r < 0.86:
            ops.append("chain_length")
        else:
            ops.append(rng.choice(["size", "capacity"]))
            args.append([])
            continue
        args.append([k])
    return {"ops": ops, "args": args}
