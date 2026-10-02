def gen(rng, size):
    ops, args = ["HitCounter"], [[]]
    t = rng.randint(1, 50)
    step = rng.choice([3, 40, 150])
    for _ in range(max(0, size - 1)):
        if rng.random() < 0.6:
            t += rng.choice([0, 0, rng.randint(0, step)])
        if rng.random() < 0.65:
            ops.append("hit")
        else:
            ops.append("get_hits")
        args.append([t])
    return {"ops": ops, "args": args}
