def gen(rng, size):
    ops, args = ["SortedSet"], [[]]
    span = rng.choice([10, 200, 10**9])
    def v():
        return rng.randint(-span, span)
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.35:
            ops.append("add"); args.append([v()])
        elif r < 0.5:
            ops.append("discard"); args.append([v()])
        elif r < 0.9:
            ops.append(rng.choice(["contains", "floor", "ceiling", "rank"])); args.append([v()])
        else:
            a, b = v(), v()
            ops.append("count_range"); args.append([min(a, b), max(a, b)])
    return {"ops": ops, "args": args}
