def gen(rng, size):
    n = rng.randint(2, 40)
    ops, args = ["MatrixGraph"], [[n]]

    def pair():
        u = rng.randrange(n)
        v = rng.randrange(n - 1)
        return [u, v if v < u else v + 1]      # never a self-loop

    for _ in range(size):
        r = rng.random()
        if r < 0.35:
            ops.append("add_edge")
            args.append(pair())
        elif r < 0.5:
            ops.append("remove_edge")
            args.append(pair())
        elif r < 0.65:
            ops.append("has_edge")
            args.append(pair())
        else:
            ops.append(rng.choice(["out_degree", "in_degree", "neighbors"]))
            args.append([rng.randrange(n)])
    return {"ops": ops, "args": args}
