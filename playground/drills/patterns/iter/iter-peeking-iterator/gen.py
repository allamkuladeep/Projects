def gen(rng, size):
    n = rng.randint(0, min(1000, max(0, size // 2)))
    nums = [rng.randint(-1000, 1000) for _ in range(n)]
    ops, args = ["PeekingIterator"], [[nums]]
    for _ in range(size - 1):
        ops.append(rng.choice(["next", "next", "peek", "has_next"]))
        args.append([])
    return {"ops": ops, "args": args}
