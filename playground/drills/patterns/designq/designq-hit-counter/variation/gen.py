def gen(rng, size):
    ops, args = ["Logger"], [[]]
    pool = ["foo", "bar", "baz", "qux", "a", "b"][: rng.randint(1, 6)]
    t = rng.randint(0, 20)
    for _ in range(max(0, size - 1)):
        if rng.random() < 0.5:
            t += rng.randint(0, 6)
        ops.append("should_print")
        args.append([t, rng.choice(pool)])
    return {"ops": ops, "args": args}
