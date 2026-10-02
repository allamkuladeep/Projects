def gen(rng, size):
    k = rng.choice([1, 2, 3, rng.randint(1, 100)])
    ops, args = ["CircularQueue"], [[k]]
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.4:
            ops.append("en_queue"); args.append([rng.randint(0, 1000)])
        elif r < 0.7:
            ops.append("de_queue"); args.append([])
        else:
            ops.append(rng.choice(["front", "rear", "is_empty", "is_full"])); args.append([])
    return {"ops": ops, "args": args}
