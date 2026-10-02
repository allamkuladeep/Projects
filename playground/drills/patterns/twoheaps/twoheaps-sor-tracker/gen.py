def gen(rng, size):
    letters = rng.choice(["ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    score_hi = rng.choice([3, 10**5])
    used = set()
    adds = gets = 0
    ops, args = ["SORTracker"], [[]]
    for _ in range(max(0, size - 1)):
        if gets < adds and rng.random() < 0.45:
            ops.append("get")
            args.append([])
            gets += 1
            continue
        name = None
        for _ in range(20):
            cand = "".join(rng.choice(letters) for _ in range(rng.randint(1, 10)))
            if cand not in used:
                name = cand
                break
        if name is None:
            continue
        used.add(name)
        ops.append("add")
        args.append([name, rng.randint(1, score_hi)])
        adds += 1
    return {"ops": ops, "args": args}
