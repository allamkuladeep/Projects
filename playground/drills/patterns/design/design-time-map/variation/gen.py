def gen(rng, size):
    keys = ["k%d" % i for i in range(rng.choice([1, 3, 10]))]
    ops, args = ["TimeMapAnyOrder"], [[]]
    for _ in range(size - 1):
        if rng.random() < 0.45:
            ops.append("set")
            args.append([rng.choice(keys), "v%d" % rng.randint(0, 99), rng.randint(1, 1000)])
        else:
            ops.append("get")
            args.append([rng.choice(keys + ["zz"]), rng.randint(1, 1000)])
    return {"ops": ops, "args": args}
