def gen(rng, size):
    pool = ["k%d" % i for i in range(rng.choice([1, 3, 10, 30]))]
    ops, args = ["AllOne"], [[]]
    counts = {}
    for _ in range(size - 1):
        r = rng.random()
        if r < 0.45:
            k = rng.choice(pool)
            ops.append("inc")
            args.append([k])
            counts[k] = counts.get(k, 0) + 1
        elif r < 0.7 and counts:
            k = rng.choice(sorted(counts))
            ops.append("dec")
            args.append([k])
            counts[k] -= 1
            if counts[k] == 0:
                del counts[k]
        else:
            ops.append(rng.choice(["get_max_key", "get_min_key"]))
            args.append([])
    return {"ops": ops, "args": args}
