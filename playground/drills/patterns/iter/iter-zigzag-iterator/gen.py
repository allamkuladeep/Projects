def gen(rng, size):
    cap = min(1000, max(0, size // 2))
    v1 = [rng.randint(-1000, 1000) for _ in range(rng.randint(0, cap))]
    v2 = [rng.randint(-1000, 1000) for _ in range(rng.randint(0, cap))]
    ops, args = ["ZigzagIterator"], [[v1, v2]]
    for _ in range(size - 1):
        ops.append(rng.choice(["next", "next", "next", "has_next"]))
        args.append([])
    return {"ops": ops, "args": args}
