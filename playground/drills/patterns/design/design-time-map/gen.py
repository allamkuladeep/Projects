def gen(rng, size):
    keys = ["k%d" % i for i in range(rng.choice([1, 3, 10]))]
    ops, args = ["TimeMap"], [[]]
    t = 0
    for _ in range(size - 1):
        if rng.random() < 0.45:
            t += rng.randint(1, 5)
            ops.append("set")
            args.append([rng.choice(keys), "v%d" % rng.randint(0, 99), t])
        else:
            ops.append("get")
            args.append([rng.choice(keys + ["zz"]), rng.randint(1, t + 3)])
    return {"ops": ops, "args": args}
