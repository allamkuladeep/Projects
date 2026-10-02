def gen(rng, size):
    hi = rng.choice([3, 20, 1000])
    ops, args = ["RandomizedSet"], [[]]
    members = set()
    for _ in range(size - 1):
        r = rng.random()
        if r < 0.4:
            v = rng.randint(-hi, hi)
            ops.append("insert")
            args.append([v])
            members.add(v)
        elif r < 0.75:
            v = rng.choice(sorted(members)) if members and rng.random() < 0.7 else rng.randint(-hi, hi)
            ops.append("remove")
            args.append([v])
            members.discard(v)
        elif members:
            ops.append("get_random")
            args.append([])
    return {"ops": ops, "args": args}
