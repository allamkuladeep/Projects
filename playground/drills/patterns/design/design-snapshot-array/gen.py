def gen(rng, size):
    length = rng.choice([1, 3, 10, 1000])
    ops, args = ["SnapshotArray"], [[length]]
    snaps = 0
    for _ in range(size - 1):
        r = rng.random()
        if r < 0.45:
            ops.append("set")
            args.append([rng.randint(0, length - 1), rng.randint(0, 10**9)])
        elif r < 0.65 or snaps == 0:
            ops.append("snap")
            args.append([])
            snaps += 1
        else:
            ops.append("get")
            args.append([rng.randint(0, length - 1), rng.randint(0, snaps - 1)])
    return {"ops": ops, "args": args}
