def gen(rng, size):
    ops, args = ["MyCalendar"], [[]]
    span = rng.choice([100, 10**4, 10**9])
    maxlen = rng.choice([1, 10, max(1, span // 50)])
    for _ in range(max(0, size - 1)):
        s = rng.randint(0, span - 1)
        e = min(span, s + rng.randint(1, maxlen))
        ops.append("book")
        args.append([s, e])
    return {"ops": ops, "args": args}
