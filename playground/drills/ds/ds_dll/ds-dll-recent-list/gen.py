def gen(rng, size):
    cap = rng.choice([1, 2, 3, rng.randint(1, 64)])
    kmax = min(200, 2 * cap + 3)
    ops, args = ["RecentList"], [[cap]]
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.7:
            ops.append("touch"); args.append([rng.randint(0, kmax)])
        elif r < 0.85:
            ops.append("remove"); args.append([rng.randint(0, kmax)])
        elif r < 0.93:
            ops.append("size"); args.append([])
        else:
            ops.append("items"); args.append([])
    return {"ops": ops, "args": args}
